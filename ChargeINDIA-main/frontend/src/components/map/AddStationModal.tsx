import React, { useState } from 'react';
import { X, Plus, Zap, MapPin, Sparkles } from 'lucide-react';
import { ConnectorType } from '../../types';
import { stationApi } from '../../services/api';
import { useAuth } from '../../context/AuthContext';

interface AddStationModalProps {
  isOpen: boolean;
  onClose: () => void;
}

export const AddStationModal: React.FC<AddStationModalProps> = ({ isOpen, onClose }) => {
  const { user, addXp } = useAuth();
  const [name, setName] = useState('');
  const [operator, setOperator] = useState('Tata Power');
  const [address, setAddress] = useState('');
  const [city, setCity] = useState('Bengaluru');
  const [lat, setLat] = useState<number>(12.9716);
  const [lng, setLng] = useState<number>(77.5946);
  const [connectorType, setConnectorType] = useState<ConnectorType>('CCS2');
  const [powerKw, setPowerKw] = useState(60);
  const [pricePerKwh, setPricePerKwh] = useState(18.5);
  const [operatingHours, setOperatingHours] = useState('24/7');
  
  const [submitting, setSubmitting] = useState(false);
  const [successMsg, setSuccessMsg] = useState('');

  if (!isOpen) return null;

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!name.trim() || !address.trim()) return;

    setSubmitting(true);
    try {
      const res = await stationApi.addStation({
        name,
        operator,
        address,
        city,
        state: 'Karnataka',
        pincode: '560001',
        latitude: lat,
        longitude: lng,
        connectors: [
          {
            id: 'c-1',
            type: connectorType,
            powerKw,
            totalCount: 2,
            availableCount: 2,
            pricePerKwh,
            pricePerMin: 0,
            flatParkingFee: 0
          }
        ],
        amenities: ['24/7 Washroom', 'Security Guard', 'EV Lounge'],
        operatingHours,
        contactPhone: '+91 1800-209-8282'
      });

      addXp(100);
      setSuccessMsg('Station submitted to admin moderation queue! +100 XP awarded.');
      setTimeout(() => {
        setSuccessMsg('');
        onClose();
      }, 2500);
    } catch (err) {
      console.error(err);
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/50 backdrop-blur-sm animate-in fade-in">
      <div className="relative w-full max-w-lg bg-white border border-slate-200 rounded-3xl p-6 shadow-2xl space-y-5">
        <button
          onClick={onClose}
          className="absolute top-5 right-5 p-2 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-500 hover:text-slate-900 cursor-pointer"
        >
          <X className="w-5 h-5" />
        </button>

        <div>
          <div className="flex items-center gap-2 text-xs font-mono text-emerald-700 font-semibold mb-1">
            <span className="w-2 h-2 rounded-full bg-emerald-500 animate-ping" />
            <span>COMMUNITY CROWDSOURCING</span>
          </div>
          <h3 className="text-xl font-bold font-display text-slate-900">Add a New Charging Station</h3>
          <p className="text-xs text-slate-500 mt-0.5">
            Help expand India&apos;s EV map. Earn +100 XP when your submission is verified.
          </p>
        </div>

        {successMsg && (
          <div className="p-4 rounded-2xl bg-emerald-50 border border-emerald-200 text-emerald-700 text-xs flex items-center gap-2">
            <Sparkles className="w-4 h-4" />
            <span>{successMsg}</span>
          </div>
        )}

        {!successMsg && (
          <form onSubmit={handleSubmit} className="space-y-4">
            <div>
              <label className="text-xs font-mono text-slate-500 block mb-1">STATION NAME</label>
              <input
                type="text"
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="e.g. Statiq Fast Hub - Phoenix Mall"
                className="w-full bg-slate-50 border border-slate-200 focus:border-emerald-500 rounded-xl px-3.5 py-2 text-xs text-slate-900 focus:outline-none"
                required
              />
            </div>

            <div className="grid grid-cols-2 gap-3">
              <div>
                <label className="text-xs font-mono text-slate-500 block mb-1">OPERATOR</label>
                <select
                  value={operator}
                  onChange={(e) => setOperator(e.target.value)}
                  className="w-full bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 text-xs text-slate-900"
                >
                  <option value="Tata Power">Tata Power</option>
                  <option value="Statiq">Statiq</option>
                  <option value="ChargeZone">ChargeZone</option>
                  <option value="Ather Grid">Ather Grid</option>
                  <option value="Jio-bp pulse">Jio-bp pulse</option>
                  <option value="Zeon Charging">Zeon Charging</option>
                  <option value="BESCOM">BESCOM</option>
                  <option value="Kazam">Kazam</option>
                </select>
              </div>

              <div>
                <label className="text-xs font-mono text-slate-500 block mb-1">CITY</label>
                <input
                  type="text"
                  value={city}
                  onChange={(e) => setCity(e.target.value)}
                  placeholder="Bengaluru"
                  className="w-full bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 text-xs text-slate-900"
                />
              </div>
            </div>

            <div>
              <label className="text-xs font-mono text-slate-500 block mb-1">FULL ADDRESS &amp; LANDMARK</label>
              <input
                type="text"
                value={address}
                onChange={(e) => setAddress(e.target.value)}
                placeholder="e.g. Level 1 Parking, Phoenix Marketcity, Whitefield"
                className="w-full bg-slate-50 border border-slate-200 focus:border-emerald-500 rounded-xl px-3.5 py-2 text-xs text-slate-900 focus:outline-none"
                required
              />
            </div>

            <div className="grid grid-cols-3 gap-3">
              <div>
                <label className="text-xs font-mono text-slate-500 block mb-1">CONNECTOR</label>
                <select
                  value={connectorType}
                  onChange={(e) => setConnectorType(e.target.value as ConnectorType)}
                  className="w-full bg-slate-50 border border-slate-200 rounded-xl px-2.5 py-2 text-xs text-slate-900"
                >
                  <option value="CCS2">CCS2 DC</option>
                  <option value="Type2">Type 2 AC</option>
                  <option value="Bharat DC-001">Bharat DC</option>
                  <option value="Ather Grid">Ather Grid</option>
                  <option value="15A Socket">15A Socket</option>
                </select>
              </div>

              <div>
                <label className="text-xs font-mono text-slate-500 block mb-1">POWER (kW)</label>
                <input
                  type="number"
                  value={powerKw}
                  onChange={(e) => setPowerKw(Number(e.target.value))}
                  className="w-full bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 text-xs text-slate-900"
                />
              </div>

              <div>
                <label className="text-xs font-mono text-slate-500 block mb-1">RATE (₹/kWh)</label>
                <input
                  type="number"
                  step="0.5"
                  value={pricePerKwh}
                  onChange={(e) => setPricePerKwh(Number(e.target.value))}
                  className="w-full bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 text-xs text-slate-900"
                />
              </div>
            </div>

            <button
              type="submit"
              disabled={submitting}
              className="w-full py-3 rounded-2xl bg-gradient-to-r from-emerald-500 to-sky-500 text-white font-bold text-sm shadow-md hover:scale-[1.01] active:scale-95 transition-all flex items-center justify-center gap-2 cursor-pointer disabled:opacity-50"
            >
              <Plus className="w-4 h-4" />
              <span>{submitting ? 'Submitting...' : 'Submit Station (+100 XP)'}</span>
            </button>
          </form>
        )}
      </div>
    </div>
  );
};
