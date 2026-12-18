import React, { useState } from 'react';
import { X, Zap, CheckCircle2, AlertTriangle, Clock, Sparkles, Car } from 'lucide-react';
import confetti from 'canvas-confetti';
import { Station, StationStatus } from '../../types';
import { checkinApi } from '../../services/api';
import { useAuth } from '../../context/AuthContext';

interface CheckinModalProps {
  station: Station | null;
  isOpen: boolean;
  onClose: () => void;
  onCheckinSuccess: (updatedStatus: any) => void;
}

const STATUS_OPTIONS: { status: StationStatus; label: string; icon: string; desc: string; color: string }[] = [
  { 
    status: 'FREE', 
    label: 'Working & Free Right Now', 
    icon: '⚡', 
    desc: 'At least 1 charging gun is open and ready to plug in',
    color: 'border-emerald-500 text-emerald-700 bg-emerald-50'
  },
  { 
    status: 'OCCUPIED', 
    label: 'Occupied / Charging', 
    icon: '⏳', 
    desc: 'All guns currently in use by charging cars',
    color: 'border-sky-500 text-sky-700 bg-sky-50'
  },
  { 
    status: 'QUEUE', 
    label: 'Queue Waiting', 
    icon: '🚗', 
    desc: 'Cars waiting in line for a charger to become free',
    color: 'border-amber-500 text-amber-700 bg-amber-50'
  },
  { 
    status: 'SLOW', 
    label: 'Slow Charging Only', 
    icon: '🐢', 
    desc: 'Charger delivering lower kW output than rated capacity',
    color: 'border-amber-500 text-amber-700 bg-amber-50'
  },
  { 
    status: 'BROKEN', 
    label: 'Out of Order / Power Cut', 
    icon: '🔴', 
    desc: 'Dispenser faulted, screen blank, or local power outage',
    color: 'border-rose-500 text-rose-700 bg-rose-50'
  },
  { 
    status: 'ICED', 
    label: 'ICEd (Blocked by Petrol/Diesel Car)', 
    icon: '🚫', 
    desc: 'EV charging bay is blocked by a non-EV petrol vehicle',
    color: 'border-rose-500 text-rose-700 bg-rose-50'
  }
];

export const CheckinModal: React.FC<CheckinModalProps> = ({
  station,
  isOpen,
  onClose,
  onCheckinSuccess
}) => {
  const { user, addXp } = useAuth();
  const [selectedStatus, setSelectedStatus] = useState<StationStatus>('FREE');
  const [queueCount, setQueueCount] = useState(1);
  const [speedKw, setSpeedKw] = useState<number | undefined>(undefined);
  const [note, setNote] = useState('');
  const [submitting, setSubmitting] = useState(false);
  const [rewardMsg, setRewardMsg] = useState<{ show: boolean; xp: number } | null>(null);

  if (!isOpen || !station) return null;

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setSubmitting(true);

    try {
      const result = await checkinApi.submitCheckin({
        stationId: station.id,
        status: selectedStatus,
        queueCount: selectedStatus === 'QUEUE' ? queueCount : 0,
        note: note.trim() || undefined,
        chargingSpeedActualKw: speedKw
      });

      // Confetti celebration for driver community contribution!
      confetti({
        particleCount: 80,
        spread: 60,
        origin: { y: 0.6 },
        colors: ['#39FF88', '#00D4FF', '#FFB800']
      });

      addXp(50);
      setRewardMsg({ show: true, xp: 50 });

      setTimeout(() => {
        onCheckinSuccess(result.liveStatus);
        setRewardMsg(null);
        onClose();
      }, 1800);
    } catch (err) {
      console.error('Checkin error:', err);
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/50 backdrop-blur-sm animate-in fade-in duration-200">
      
      <div className="relative w-full max-w-lg bg-white border border-slate-200 rounded-3xl p-6 shadow-2xl space-y-5 overflow-hidden">
        
        {/* Top Header */}
        <div className="flex items-start justify-between border-b border-slate-200 pb-4">
          <div>
            <div className="flex items-center gap-2 text-xs font-mono text-emerald-700 font-semibold mb-1">
              <span className="w-2 h-2 rounded-full bg-emerald-500 animate-ping" />
              <span>WAZE FOR EV CHARGERS &bull; LIVE CHECK-IN</span>
            </div>
            <h3 className="text-xl font-bold font-display text-slate-900">Report Status at Station</h3>
            <p className="text-xs text-slate-500 mt-0.5">{station.name}</p>
          </div>

          <button
            onClick={onClose}
            className="p-2 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-500 hover:text-slate-900 transition-colors cursor-pointer"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* XP Reward Overlay */}
        {rewardMsg && (
          <div className="p-6 rounded-2xl bg-gradient-to-br from-emerald-50 via-sky-50 to-white border border-emerald-200 text-center space-y-2 animate-in zoom-in-95">
            <Sparkles className="w-10 h-10 text-emerald-600 mx-auto animate-bounce" />
            <div className="text-2xl font-black font-display text-slate-900">+{rewardMsg.xp} XP Earned!</div>
            <p className="text-xs text-slate-600">
              Thank you for keeping Indian charging status live for fellow EV drivers!
            </p>
          </div>
        )}

        {!rewardMsg && (
          <form onSubmit={handleSubmit} className="space-y-4">
            
            {/* Status Options Grid */}
            <div className="space-y-2">
              <label className="text-xs font-mono text-slate-500 block">
                WHAT IS THE CHARGER STATUS RIGHT NOW?
              </label>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                {STATUS_OPTIONS.map((opt) => {
                  const isSelected = selectedStatus === opt.status;
                  return (
                    <button
                      key={opt.status}
                      type="button"
                      onClick={() => setSelectedStatus(opt.status)}
                      className={`p-3 rounded-2xl border text-left transition-all cursor-pointer flex flex-col justify-between ${
                        isSelected
                          ? `${opt.color} ring-2 ring-current font-bold shadow-sm`
                          : 'bg-slate-50 border-slate-200 text-slate-700 hover:border-slate-300'
                      }`}
                    >
                      <div className="flex items-center gap-2 text-sm">
                        <span className="text-lg">{opt.icon}</span>
                        <span>{opt.label}</span>
                      </div>
                      <p className="text-[10px] text-slate-500 mt-1 line-clamp-2 leading-tight">
                        {opt.desc}
                      </p>
                    </button>
                  );
                })}
              </div>
            </div>

            {/* Queue Slider if status is QUEUE */}
            {selectedStatus === 'QUEUE' && (
              <div className="p-3.5 rounded-2xl bg-amber-50 border border-amber-200 space-y-2 animate-in fade-in">
                <div className="flex items-center justify-between text-xs font-mono">
                  <span className="text-slate-700">HOW MANY CARS IN LINE?</span>
                  <span className="text-amber-700 font-bold text-sm">{queueCount} {queueCount === 1 ? 'car' : 'cars'} waiting</span>
                </div>
                <input
                  type="range"
                  min="1"
                  max="6"
                  value={queueCount}
                  onChange={(e) => setQueueCount(Number(e.target.value))}
                  className="w-full accent-amber-500 h-2 bg-amber-200 rounded-lg cursor-pointer"
                />
              </div>
            )}

            {/* Optional Charging Speed */}
            {selectedStatus === 'FREE' && (
              <div className="p-3 rounded-2xl bg-slate-50 border border-slate-200 flex items-center justify-between text-xs">
                <span className="text-slate-700">Delivering peak speed? (Optional):</span>
                <input
                  type="number"
                  placeholder="e.g. 58 kW"
                  value={speedKw || ''}
                  onChange={(e) => setSpeedKw(Number(e.target.value))}
                  className="w-24 bg-white border border-slate-200 rounded-xl px-2.5 py-1.5 text-right text-slate-900 focus:outline-none focus:border-emerald-500"
                />
              </div>
            )}

            {/* Note text input */}
            <div>
              <label className="text-xs font-mono text-slate-500 block mb-1">
                OPTIONAL DRIVER NOTE
              </label>
              <input
                type="text"
                value={note}
                onChange={(e) => setNote(e.target.value)}
                placeholder="e.g. Gun 1 working fast, coffee shop open 24/7"
                className="w-full bg-slate-50 border border-slate-200 focus:border-emerald-500 rounded-xl px-3.5 py-2.5 text-xs text-slate-900 placeholder-slate-400 focus:outline-none"
              />
            </div>

            {/* Submit Button */}
            <button
              type="submit"
              disabled={submitting}
              className="w-full py-3.5 rounded-2xl bg-gradient-to-r from-emerald-500 to-sky-500 text-white font-bold text-sm shadow-md hover:scale-[1.01] active:scale-95 transition-all flex items-center justify-center gap-2 cursor-pointer disabled:opacity-50"
            >
              <Zap className="w-4 h-4 fill-white" />
              <span>{submitting ? 'Broadcasting Status...' : 'Broadcast Live Status (+50 XP)'}</span>
            </button>

          </form>
        )}

      </div>
    </div>
  );
};
