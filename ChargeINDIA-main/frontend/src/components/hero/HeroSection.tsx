import React, { useMemo, useRef, useState, useEffect } from 'react';
import {
  Search,
  LocateFixed,
  Mic,
  MapPin,
  Zap,
  CheckCircle2,
  Clock,
  AlertTriangle,
  Activity,
  X
} from 'lucide-react';
import { Station } from '../../types';

interface HeroSectionProps {
  searchQuery: string;
  onSearchChange: (q: string) => void;
  onSearchSubmit: () => void;
  onToggleNearMe: () => void;
  isNearMeActive: boolean;
  onOpenVoice: () => void;
  onSelectStation: (st: Station) => void;
  stations: Station[];
}

const POPULAR_LOCATIONS = [
  'Indiranagar',
  'Koramangala',
  'BKC',
  'Cyber City',
  'Hitec City',
  'MG Road',
  'Whitefield',
  'Lower Parel'
];

export const HeroSection: React.FC<HeroSectionProps> = ({
  searchQuery,
  onSearchChange,
  onSearchSubmit,
  onToggleNearMe,
  isNearMeActive,
  onOpenVoice,
  onSelectStation,
  stations
}) => {
  const [focused, setFocused] = useState(false);
  const wrapperRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const onDocClick = (e: MouseEvent) => {
      if (wrapperRef.current && !wrapperRef.current.contains(e.target as Node)) {
        setFocused(false);
      }
    };
    document.addEventListener('mousedown', onDocClick);
    return () => document.removeEventListener('mousedown', onDocClick);
  }, []);

  const suggestions = useMemo(() => {
    const q = searchQuery.trim().toLowerCase();
    if (!q) return [];
    return stations
      .filter(
        (s) =>
          s.name.toLowerCase().includes(q) ||
          s.address.toLowerCase().includes(q) ||
          s.operator.toLowerCase().includes(q) ||
          s.city.toLowerCase().includes(q)
      )
      .slice(0, 5);
  }, [stations, searchQuery]);

  const summary = useMemo(() => {
    let available = 0;
    let inUse = 0;
    let queue = 0;
    let offline = 0;
    for (const s of stations) {
      const st = s.status?.state;
      if (st === 'FREE') available += 1;
      else if (st === 'OCCUPIED') inUse += 1;
      else if (st === 'QUEUE' || st === 'SLOW') queue += 1;
      else offline += 1;
    }
    return { total: stations.length, available, inUse, queue, offline };
  }, [stations]);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setFocused(false);
    onSearchSubmit();
  };

  return (
    <section className="relative pt-8 pb-6 px-4 sm:px-6 lg:px-8 max-w-[1440px] mx-auto">
      {/* Subtle atmospheric glow */}
      <div className="pointer-events-none absolute -top-10 left-1/2 -translate-x-1/2 w-full max-w-4xl h-64 rounded-full bg-gradient-to-r from-emerald-400/12 via-cyan-400/12 to-emerald-400/8 dark:from-emerald-500/10 dark:via-cyan-500/10 dark:to-transparent blur-3xl -z-10" />

      <div className="max-w-3xl mx-auto text-center space-y-3.5">
        <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-white dark:bg-[#151F30] border border-slate-200 dark:border-slate-700/80 text-[11px] font-semibold text-slate-600 dark:text-slate-300 shadow-sm">
          <span className="w-1.5 h-1.5 rounded-full bg-[#16A34A] animate-pulse" />
          <span>Live EV Charger Availability Across India</span>
        </div>

        <h1 className="text-3xl sm:text-5xl font-extrabold tracking-tight text-[#0F172A] dark:text-[#F8FAFC] leading-[1.08]">
          Find Your{' '}
          <span className="text-transparent bg-clip-text bg-gradient-to-r from-[#059669] to-[#06B6D4]">
            Next Charge.
          </span>
        </h1>

        <p className="text-sm sm:text-base text-[#64748B] dark:text-slate-400 max-w-xl mx-auto leading-relaxed">
          Discover nearby EV charging stations, check live availability and reserve your charging slot.
        </p>

        {/* Large Location Search Bar */}
        <div ref={wrapperRef} className="relative pt-2 text-left">
          <form
            onSubmit={handleSubmit}
            className={`flex items-center gap-2 p-1.5 pl-4 rounded-2xl bg-white dark:bg-[#151F30] border transition-all duration-200 ${
              focused
                ? 'border-[#059669] dark:border-[#10B981] ring-4 ring-emerald-500/12 dark:ring-emerald-500/20 shadow-lg shadow-slate-900/8'
                : 'border-slate-200 dark:border-slate-700/80 shadow-md shadow-slate-900/5 dark:shadow-black/30'
            }`}
          >
            <Search className="w-5 h-5 text-slate-400 shrink-0" />
            <input
              type="text"
              value={searchQuery}
              onFocus={() => setFocused(true)}
              onChange={(e) => onSearchChange(e.target.value)}
              placeholder="Search area, mall, tech park, or operator (e.g. Indiranagar, Tata Power)..."
              className="flex-1 min-w-0 bg-transparent py-2.5 text-sm text-[#0F172A] dark:text-[#F8FAFC] placeholder-slate-400 dark:placeholder-slate-500 focus:outline-none"
            />
            {searchQuery && (
              <button
                type="button"
                onClick={() => onSearchChange('')}
                className="p-1.5 rounded-lg text-slate-400 hover:text-slate-700 dark:hover:text-slate-200 cursor-pointer"
                aria-label="Clear search"
              >
                <X className="w-4 h-4" />
              </button>
            )}
            <button
              type="button"
              onClick={onOpenVoice}
              title="Voice search"
              aria-label="Voice search"
              className="p-2.5 rounded-xl text-slate-500 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800 hover:text-[#059669] dark:hover:text-[#10B981] transition-colors cursor-pointer shrink-0"
            >
              <Mic className="w-4 h-4" />
            </button>
            <button
              type="button"
              onClick={onToggleNearMe}
              className={`hidden sm:inline-flex items-center gap-1.5 px-3.5 py-2.5 rounded-xl text-xs font-semibold transition-all cursor-pointer shrink-0 ${
                isNearMeActive
                  ? 'bg-gradient-to-r from-[#059669] to-[#06B6D4] text-white shadow-sm'
                  : 'bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-200 hover:bg-emerald-50 dark:hover:bg-emerald-500/15 hover:text-[#059669] dark:hover:text-[#10B981]'
              }`}
            >
              <LocateFixed className="w-3.5 h-3.5" />
              <span>{isNearMeActive ? 'GPS On' : 'Near Me'}</span>
            </button>
            <button
              type="submit"
              className="px-4 sm:px-5 py-2.5 rounded-xl bg-gradient-to-r from-[#059669] to-[#06B6D4] text-white text-xs sm:text-sm font-semibold shadow-sm hover:opacity-95 active:scale-[0.98] transition-all cursor-pointer shrink-0"
            >
              Search
            </button>
          </form>

          {/* Search Suggestions Dropdown */}
          {focused && suggestions.length > 0 && (
            <div className="absolute left-0 right-0 mt-2 bg-white dark:bg-[#151F30] border border-slate-200 dark:border-slate-700/80 rounded-2xl shadow-2xl shadow-slate-900/12 dark:shadow-black/50 overflow-hidden z-30 modal-enter">
              <div className="px-3.5 py-2 border-b border-slate-100 dark:border-slate-800 text-[11px] font-semibold text-slate-400 uppercase tracking-wider">
                Matching Charging Hubs
              </div>
              {suggestions.map((st) => (
                <button
                  key={st.id}
                  type="button"
                  onClick={() => {
                    onSelectStation(st);
                    setFocused(false);
                    onSearchSubmit();
                  }}
                  className="w-full px-4 py-2.5 flex items-center justify-between gap-3 text-left hover:bg-slate-50 dark:hover:bg-slate-800/70 transition-colors cursor-pointer"
                >
                  <div className="min-w-0 flex items-center gap-2.5">
                    <MapPin className="w-4 h-4 text-[#059669] dark:text-[#10B981] shrink-0" />
                    <div className="min-w-0">
                      <div className="text-sm font-semibold text-slate-900 dark:text-slate-100 truncate">
                        {st.name}
                      </div>
                      <div className="text-xs text-slate-500 dark:text-slate-400 truncate">
                        {st.operator} &bull; {st.address}
                      </div>
                    </div>
                  </div>
                  <span className="text-[11px] font-semibold text-[#059669] dark:text-[#10B981] shrink-0">
                    {Math.max(...st.connectors.map((c) => c.powerKw), 30)} kW
                  </span>
                </button>
              ))}
            </div>
          )}
        </div>

        {/* Popular Locations */}
        <div className="flex items-center justify-center flex-wrap gap-1.5 pt-1 text-xs">
          <span className="text-slate-400 dark:text-slate-500 font-medium mr-1">Popular:</span>
          {POPULAR_LOCATIONS.map((loc) => (
            <button
              key={loc}
              type="button"
              onClick={() => {
                onSearchChange(loc);
                onSearchSubmit();
              }}
              className={`px-2.5 py-1 rounded-full border transition-all cursor-pointer ${
                searchQuery.toLowerCase() === loc.toLowerCase()
                  ? 'bg-[#059669] border-[#059669] text-white font-semibold'
                  : 'bg-white dark:bg-[#151F30] border-slate-200 dark:border-slate-700/80 text-slate-600 dark:text-slate-300 hover:border-emerald-400 dark:hover:border-emerald-500 hover:text-[#059669] dark:hover:text-[#10B981]'
              }`}
            >
              {loc}
            </button>
          ))}
        </div>
      </div>

      {/* Live Availability Summary Strip (derived from real loaded stations) */}
      <div className="mt-6 grid grid-cols-2 sm:grid-cols-5 gap-2.5 max-w-4xl mx-auto">
        <div className="flex items-center gap-2.5 px-3.5 py-2.5 rounded-2xl bg-white dark:bg-[#151F30] border border-slate-200 dark:border-slate-800 shadow-sm">
          <div className="w-8 h-8 rounded-xl bg-slate-100 dark:bg-slate-800 flex items-center justify-center text-slate-700 dark:text-slate-200 shrink-0">
            <Zap className="w-4 h-4" />
          </div>
          <div className="leading-tight">
            <div className="text-base font-bold text-slate-900 dark:text-slate-50">{summary.total}</div>
            <div className="text-[11px] text-slate-500 dark:text-slate-400">Stations</div>
          </div>
        </div>

        <div className="flex items-center gap-2.5 px-3.5 py-2.5 rounded-2xl bg-white dark:bg-[#151F30] border border-slate-200 dark:border-slate-800 shadow-sm">
          <div className="w-8 h-8 rounded-xl bg-emerald-50 dark:bg-emerald-500/15 flex items-center justify-center text-[#16A34A] shrink-0">
            <CheckCircle2 className="w-4 h-4" />
          </div>
          <div className="leading-tight">
            <div className="text-base font-bold text-slate-900 dark:text-slate-50">{summary.available}</div>
            <div className="text-[11px] text-slate-500 dark:text-slate-400">Available</div>
          </div>
        </div>

        <div className="flex items-center gap-2.5 px-3.5 py-2.5 rounded-2xl bg-white dark:bg-[#151F30] border border-slate-200 dark:border-slate-800 shadow-sm">
          <div className="w-8 h-8 rounded-xl bg-sky-50 dark:bg-sky-500/15 flex items-center justify-center text-[#0EA5E9] shrink-0">
            <Activity className="w-4 h-4" />
          </div>
          <div className="leading-tight">
            <div className="text-base font-bold text-slate-900 dark:text-slate-50">{summary.inUse}</div>
            <div className="text-[11px] text-slate-500 dark:text-slate-400">In Use</div>
          </div>
        </div>

        <div className="flex items-center gap-2.5 px-3.5 py-2.5 rounded-2xl bg-white dark:bg-[#151F30] border border-slate-200 dark:border-slate-800 shadow-sm">
          <div className="w-8 h-8 rounded-xl bg-amber-50 dark:bg-amber-500/15 flex items-center justify-center text-[#F59E0B] shrink-0">
            <Clock className="w-4 h-4" />
          </div>
          <div className="leading-tight">
            <div className="text-base font-bold text-slate-900 dark:text-slate-50">{summary.queue}</div>
            <div className="text-[11px] text-slate-500 dark:text-slate-400">Queue / Slow</div>
          </div>
        </div>

        <div className="col-span-2 sm:col-span-1 flex items-center gap-2.5 px-3.5 py-2.5 rounded-2xl bg-white dark:bg-[#151F30] border border-slate-200 dark:border-slate-800 shadow-sm">
          <div className="w-8 h-8 rounded-xl bg-rose-50 dark:bg-rose-500/15 flex items-center justify-center text-[#F43F5E] shrink-0">
            <AlertTriangle className="w-4 h-4" />
          </div>
          <div className="leading-tight">
            <div className="text-base font-bold text-slate-900 dark:text-slate-50">{summary.offline}</div>
            <div className="text-[11px] text-slate-500 dark:text-slate-400">Offline / ICEd</div>
          </div>
        </div>
      </div>
    </section>
  );
};
