import React, { useState, useEffect } from 'react';
import { X, Zap, Car, MapPin, LogOut, User as UserIcon } from 'lucide-react';
import { useAuth } from '../../context/AuthContext';
import { useToast } from '../../context/ToastContext';
import { User } from '../../types';

interface PhoneAuthModalProps {
  isOpen: boolean;
  onClose: () => void;
}

const EV_MODELS = [
  'Tata Nexon EV Max',
  'Tata Curvv EV (55kWh)',
  'Tata Punch EV (35kWh)',
  'Tata Tiago EV (24kWh)',
  'Mahindra XUV400 (39.4kWh)',
  'MG ZS EV (50.3kWh)',
  'Hyundai Ioniq 5 (72.6kWh)',
  'BYD Atto 3 (60.48kWh)',
  'Ather 450X (3.7kWh)',
  'Ola S1 Pro Gen 2 (4kWh)'
];

export const PhoneAuthModal: React.FC<PhoneAuthModalProps> = ({ isOpen, onClose }) => {
  const { user, login, logout, updateUser } = useAuth();
  const { showToast } = useToast();

  const [name, setName] = useState(user?.name || '');
  const [evModel, setEvModel] = useState(user?.evModel || 'Tata Nexon EV Max');
  const [city, setCity] = useState(user?.city || 'Bengaluru');

  useEffect(() => {
    if (isOpen) {
      setName(user?.name || '');
      setEvModel(user?.evModel || 'Tata Nexon EV Max');
      setCity(user?.city || 'Bengaluru');
    }
  }, [isOpen, user]);

  if (!isOpen) return null;

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    const cleanName = name.trim();
    if (!cleanName) return;

    if (user) {
      updateUser({ name: cleanName, evModel, city: city.trim() || 'Bengaluru' });
      showToast({ type: 'success', title: 'Profile updated', message: `${cleanName} • ${evModel}` });
      onClose();
      return;
    }

    const newUser: User = {
      id: `usr-${Date.now().toString(36)}`,
      phone: '',
      name: cleanName,
      city: city.trim() || 'Bengaluru',
      evModel,
      evBatteryKwh: 40.5,
      evClaimedRangeKm: 437,
      evRealRangeKm: 285,
      xp: 100,
      level: 1,
      rankTitle: 'Charger Scout',
      badges: [],
      checkinsCount: 0,
      stationsAddedCount: 0,
      reviewsCount: 0,
      isVerifiedDriver: true,
      isAdmin: false
    };

    login(null, newUser);
    showToast({ type: 'success', title: `Welcome, ${cleanName}`, message: 'Driver profile saved.' });
    onClose();
  };

  const handleLogout = () => {
    logout();
    showToast({ type: 'info', title: 'Signed out' });
    onClose();
  };

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/55 backdrop-blur-sm"
      onClick={onClose}
    >
      <div
        onClick={(e) => e.stopPropagation()}
        className="relative w-full max-w-md bg-white dark:bg-[#151F30] border border-slate-200 dark:border-slate-700/80 rounded-3xl p-6 shadow-2xl space-y-5 modal-enter"
      >
        <button
          type="button"
          onClick={onClose}
          aria-label="Close"
          className="absolute top-5 right-5 p-2 rounded-xl bg-slate-100 dark:bg-slate-800 hover:bg-slate-200 dark:hover:bg-slate-700 text-slate-500 dark:text-slate-300 cursor-pointer"
        >
          <X className="w-4 h-4" />
        </button>

        <div>
          <div className="inline-flex items-center gap-1.5 text-[11px] font-semibold text-[#059669] dark:text-[#10B981] uppercase tracking-wider mb-1">
            <Zap className="w-3.5 h-3.5" />
            <span>{user ? 'Driver Profile' : 'Driver Setup'}</span>
          </div>
          <h3 className="text-xl font-bold text-slate-900 dark:text-slate-50">
            {user ? 'Manage Your Profile' : 'Set Up Your EV Profile'}
          </h3>
          <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">
            Personalize your vehicle model and city for accurate range, cost, and slot bookings.
          </p>
        </div>

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="text-[11px] font-semibold text-slate-500 dark:text-slate-400 uppercase tracking-wider flex items-center gap-1 mb-1.5">
              <UserIcon className="w-3.5 h-3.5 text-[#059669]" /> Name
            </label>
            <input
              type="text"
              value={name}
              onChange={(e) => setName(e.target.value)}
              placeholder="Enter your name"
              required
              className="w-full bg-slate-50 dark:bg-[#0B1220] border border-slate-200 dark:border-slate-700 focus:border-[#059669] rounded-xl px-3.5 py-2.5 text-sm text-slate-900 dark:text-slate-100 focus:outline-none"
            />
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
            <div>
              <label className="text-[11px] font-semibold text-slate-500 dark:text-slate-400 uppercase tracking-wider flex items-center gap-1 mb-1.5">
                <Car className="w-3.5 h-3.5 text-[#06B6D4]" /> EV Model
              </label>
              <select
                value={evModel}
                onChange={(e) => setEvModel(e.target.value)}
                className="w-full bg-slate-50 dark:bg-[#0B1220] border border-slate-200 dark:border-slate-700 rounded-xl px-3 py-2.5 text-xs text-slate-900 dark:text-slate-100 focus:outline-none focus:border-[#059669]"
              >
                {EV_MODELS.map((m) => (
                  <option key={m} value={m}>
                    {m}
                  </option>
                ))}
              </select>
            </div>

            <div>
              <label className="text-[11px] font-semibold text-slate-500 dark:text-slate-400 uppercase tracking-wider flex items-center gap-1 mb-1.5">
                <MapPin className="w-3.5 h-3.5 text-[#059669]" /> City
              </label>
              <input
                type="text"
                value={city}
                onChange={(e) => setCity(e.target.value)}
                placeholder="Bengaluru"
                className="w-full bg-slate-50 dark:bg-[#0B1220] border border-slate-200 dark:border-slate-700 rounded-xl px-3 py-2.5 text-xs text-slate-900 dark:text-slate-100 focus:outline-none focus:border-[#059669]"
              />
            </div>
          </div>

          <div className="flex items-center gap-2 pt-1">
            <button
              type="submit"
              disabled={!name.trim()}
              className="flex-1 py-3 rounded-2xl bg-gradient-to-r from-[#059669] to-[#06B6D4] text-white font-semibold text-sm shadow-md hover:opacity-95 transition-opacity cursor-pointer disabled:opacity-50"
            >
              {user ? 'Save Changes' : 'Continue'}
            </button>
            {user && (
              <button
                type="button"
                onClick={handleLogout}
                className="px-4 py-3 rounded-2xl bg-rose-50 dark:bg-rose-500/15 hover:bg-rose-100 dark:hover:bg-rose-500/25 border border-rose-200 dark:border-rose-500/30 text-rose-600 dark:text-rose-400 font-semibold text-sm inline-flex items-center gap-1.5 cursor-pointer"
              >
                <LogOut className="w-4 h-4" />
                <span>Sign out</span>
              </button>
            )}
          </div>
        </form>
      </div>
    </div>
  );
};
