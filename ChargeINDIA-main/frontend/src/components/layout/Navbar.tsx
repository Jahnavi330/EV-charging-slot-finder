import React, { useState, useRef, useEffect } from 'react';
import {
  Zap,
  Compass,
  Map,
  CalendarCheck,
  LayoutDashboard,
  Bell,
  Sun,
  Moon,
  Plus,
  Mic,
  Globe,
  ChevronDown,
  Bot,
  Gauge,
  Users,
  IndianRupee,
  Radar
} from 'lucide-react';
import { useAuth } from '../../context/AuthContext';
import { useTheme } from '../../context/ThemeContext';
import { useLanguage, SUPPORTED_LANGUAGES, LanguageCode } from '../../context/LanguageContext';
import { useLiveSocket } from '../../context/LiveSocketContext';
import { Checkin } from '../../types';

export type ActiveTab = 'map' | 'bookings' | 'copilot' | 'savings' | 'simulator' | 'community';

interface NavbarProps {
  activeTab: ActiveTab;
  onTabChange: (tab: ActiveTab) => void;
  onJumpToMap: () => void;
  onOpenAuth: () => void;
  onOpenAddStation: () => void;
  onOpenVoice: () => void;
  onOpenAR: () => void;
  onSelectStationById?: (stationId: string) => void;
  activeBookingsCount?: number;
  recentCheckins?: Checkin[];
}

export const Navbar: React.FC<NavbarProps> = ({
  activeTab,
  onTabChange,
  onJumpToMap,
  onOpenAuth,
  onOpenAddStation,
  onOpenVoice,
  onOpenAR,
  onSelectStationById,
  activeBookingsCount = 0,
  recentCheckins = []
}) => {
  const { user } = useAuth();
  const { isDark, toggleTheme } = useTheme();
  const { currentLanguage, setLanguage } = useLanguage();
  const { isConnected } = useLiveSocket();

  const [toolsOpen, setToolsOpen] = useState(false);
  const [notifOpen, setNotifOpen] = useState(false);
  const [langOpen, setLangOpen] = useState(false);
  const [seenNotifs, setSeenNotifs] = useState(false);

  const toolsRef = useRef<HTMLDivElement>(null);
  const notifRef = useRef<HTMLDivElement>(null);
  const langRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const onDocClick = (e: MouseEvent) => {
      if (toolsRef.current && !toolsRef.current.contains(e.target as Node)) setToolsOpen(false);
      if (notifRef.current && !notifRef.current.contains(e.target as Node)) setNotifOpen(false);
      if (langRef.current && !langRef.current.contains(e.target as Node)) setLangOpen(false);
    };
    document.addEventListener('mousedown', onDocClick);
    return () => document.removeEventListener('mousedown', onDocClick);
  }, []);

  const isDashboardActive = ['savings', 'copilot', 'simulator', 'community'].includes(activeTab);
  const hasUnread = !seenNotifs && (recentCheckins.length > 0 || activeBookingsCount > 0);

  return (
    <header className="sticky top-0 z-40 w-full bg-white/85 dark:bg-[#0B1220]/85 backdrop-blur-xl border-b border-slate-200/80 dark:border-slate-800/80 transition-colors">
      <div className="max-w-[1440px] mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between gap-3">
        {/* Brand */}
        <button
          type="button"
          onClick={() => onTabChange('map')}
          className="flex items-center gap-2.5 cursor-pointer group shrink-0 text-left"
        >
          <div className="w-9 h-9 rounded-xl bg-gradient-to-br from-[#059669] to-[#06B6D4] flex items-center justify-center shadow-sm shadow-emerald-600/25 transition-transform duration-200 group-hover:scale-105">
            <Zap className="w-5 h-5 text-white fill-white" />
          </div>
          <div className="leading-none">
            <div className="text-[17px] font-bold tracking-tight text-slate-900 dark:text-slate-50">
              Charge<span className="text-[#059669] dark:text-[#10B981]">India</span>
            </div>
            <div className="text-[10px] font-medium text-slate-500 dark:text-slate-400 mt-0.5 flex items-center gap-1">
              <span
                className={`w-1.5 h-1.5 rounded-full ${
                  isConnected ? 'bg-emerald-500 animate-pulse' : 'bg-slate-400'
                }`}
              />
              <span>EV Hub Network</span>
            </div>
          </div>
        </button>

        {/* Primary Desktop Navigation */}
        <nav className="hidden lg:flex items-center gap-1 bg-slate-100/90 dark:bg-[#151F30] p-1 rounded-full border border-slate-200/80 dark:border-slate-700/60">
          <button
            type="button"
            onClick={() => {
              onTabChange('map');
              window.scrollTo({ top: 0, behavior: 'smooth' });
            }}
            className={`px-3.5 py-1.5 rounded-full text-xs font-semibold transition-all flex items-center gap-1.5 cursor-pointer ${
              activeTab === 'map'
                ? 'bg-white dark:bg-slate-800 text-slate-900 dark:text-white shadow-sm'
                : 'text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white'
            }`}
          >
            <Compass className="w-3.5 h-3.5 text-[#059669] dark:text-[#10B981]" />
            <span>Explore</span>
          </button>

          <button
            type="button"
            onClick={onJumpToMap}
            className="px-3.5 py-1.5 rounded-full text-xs font-semibold transition-all flex items-center gap-1.5 cursor-pointer text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white hover:bg-white/60 dark:hover:bg-slate-800/60"
          >
            <Map className="w-3.5 h-3.5 text-[#06B6D4]" />
            <span>Map</span>
          </button>

          <button
            type="button"
            onClick={() => onTabChange('bookings')}
            className={`px-3.5 py-1.5 rounded-full text-xs font-semibold transition-all flex items-center gap-1.5 cursor-pointer ${
              activeTab === 'bookings'
                ? 'bg-white dark:bg-slate-800 text-slate-900 dark:text-white shadow-sm'
                : 'text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white'
            }`}
          >
            <CalendarCheck className="w-3.5 h-3.5 text-[#059669] dark:text-[#10B981]" />
            <span>Bookings</span>
            {activeBookingsCount > 0 && (
              <span className="px-1.5 py-0.2 rounded-full text-[10px] font-bold bg-[#059669] text-white">
                {activeBookingsCount}
              </span>
            )}
          </button>

          {/* Dashboard dropdown containing existing Savings, Copilot, Drain Sim & Community */}
          <div ref={toolsRef} className="relative">
            <button
              type="button"
              onClick={() => setToolsOpen((p) => !p)}
              className={`px-3.5 py-1.5 rounded-full text-xs font-semibold transition-all flex items-center gap-1.5 cursor-pointer ${
                isDashboardActive
                  ? 'bg-white dark:bg-slate-800 text-slate-900 dark:text-white shadow-sm'
                  : 'text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white'
              }`}
            >
              <LayoutDashboard className="w-3.5 h-3.5 text-[#06B6D4]" />
              <span>Dashboard</span>
              <ChevronDown
                className={`w-3 h-3 transition-transform ${toolsOpen ? 'rotate-180' : ''}`}
              />
            </button>

            {toolsOpen && (
              <div className="absolute left-0 mt-2 w-60 bg-white dark:bg-[#151F30] border border-slate-200 dark:border-slate-700/80 rounded-2xl shadow-xl shadow-slate-900/10 dark:shadow-black/50 p-1.5 z-50 modal-enter">
                {[
                  {
                    id: 'savings' as ActiveTab,
                    label: 'Savings Calculator',
                    desc: 'EV vs petrol monthly costs',
                    icon: IndianRupee
                  },
                  {
                    id: 'copilot' as ActiveTab,
                    label: 'Range Copilot',
                    desc: 'AI highway trip planner',
                    icon: Bot
                  },
                  {
                    id: 'simulator' as ActiveTab,
                    label: 'Drain Simulator',
                    desc: 'Indian heat, AC & traffic loss',
                    icon: Gauge
                  },
                  {
                    id: 'community' as ActiveTab,
                    label: 'Community Feed',
                    desc: 'Driver logs & leaderboards',
                    icon: Users
                  }
                ].map((item) => {
                  const Icon = item.icon;
                  const active = activeTab === item.id;
                  return (
                    <button
                      key={item.id}
                      type="button"
                      onClick={() => {
                        onTabChange(item.id);
                        setToolsOpen(false);
                      }}
                      className={`w-full flex items-start gap-2.5 p-2.5 rounded-xl text-left transition-colors cursor-pointer ${
                        active
                          ? 'bg-emerald-50 dark:bg-emerald-500/15 text-[#059669] dark:text-[#10B981]'
                          : 'text-slate-700 dark:text-slate-200 hover:bg-slate-50 dark:hover:bg-slate-800/70'
                      }`}
                    >
                      <div
                        className={`w-8 h-8 rounded-lg flex items-center justify-center shrink-0 ${
                          active
                            ? 'bg-[#059669] text-white'
                            : 'bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300'
                        }`}
                      >
                        <Icon className="w-4 h-4" />
                      </div>
                      <div>
                        <div className="text-xs font-semibold">{item.label}</div>
                        <div className="text-[11px] text-slate-500 dark:text-slate-400">
                          {item.desc}
                        </div>
                      </div>
                    </button>
                  );
                })}
              </div>
            )}
          </div>
        </nav>

        {/* Right Actions */}
        <div className="flex items-center gap-1.5 sm:gap-2">
          <button
            type="button"
            onClick={onOpenAddStation}
            className="hidden sm:inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-emerald-50 dark:bg-emerald-500/15 hover:bg-emerald-100 dark:hover:bg-emerald-500/25 border border-emerald-200 dark:border-emerald-500/30 text-xs font-semibold text-[#059669] dark:text-[#10B981] transition-colors cursor-pointer"
            title="Add Charging Station"
          >
            <Plus className="w-3.5 h-3.5" />
            <span>Add Hub</span>
          </button>

          <button
            type="button"
            onClick={onOpenVoice}
            className="hidden md:flex p-2 rounded-full text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 border border-transparent hover:border-slate-200 dark:hover:border-slate-700 transition-colors cursor-pointer"
            title="Voice Search"
            aria-label="Voice Search"
          >
            <Mic className="w-4 h-4" />
          </button>

          <button
            type="button"
            onClick={onOpenAR}
            className="hidden md:flex p-2 rounded-full text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 border border-transparent hover:border-slate-200 dark:hover:border-slate-700 transition-colors cursor-pointer"
            title="AR Station Finder"
            aria-label="AR Station Finder"
          >
            <Radar className="w-4 h-4" />
          </button>

          {/* Language Selector */}
          <div ref={langRef} className="relative hidden sm:block">
            <button
              type="button"
              onClick={() => setLangOpen((p) => !p)}
              className="px-2.5 py-1.5 rounded-full text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 text-xs font-semibold flex items-center gap-1 cursor-pointer transition-colors"
              aria-label="Select Language"
            >
              <Globe className="w-3.5 h-3.5 text-[#06B6D4]" />
              <span className="uppercase">{currentLanguage}</span>
            </button>

            {langOpen && (
              <div className="absolute right-0 mt-2 w-36 bg-white dark:bg-[#151F30] border border-slate-200 dark:border-slate-700/80 rounded-2xl shadow-xl py-1 z-50 modal-enter">
                {SUPPORTED_LANGUAGES.map((lang) => (
                  <button
                    key={lang.code}
                    type="button"
                    onClick={() => {
                      setLanguage(lang.code as LanguageCode);
                      setLangOpen(false);
                    }}
                    className={`w-full px-3 py-1.5 text-left text-xs flex items-center justify-between hover:bg-slate-50 dark:hover:bg-slate-800 cursor-pointer ${
                      currentLanguage === lang.code
                        ? 'text-[#059669] dark:text-[#10B981] font-semibold'
                        : 'text-slate-700 dark:text-slate-200'
                    }`}
                  >
                    <span>{lang.nativeName}</span>
                    <span className="text-[10px] text-slate-400 uppercase">{lang.code}</span>
                  </button>
                ))}
              </div>
            )}
          </div>

          {/* Notification Bell */}
          <div ref={notifRef} className="relative">
            <button
              type="button"
              onClick={() => {
                setNotifOpen((p) => !p);
                setSeenNotifs(true);
              }}
              className="relative p-2 rounded-full text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors cursor-pointer"
              title="Notifications"
              aria-label="Notifications"
            >
              <Bell className="w-4 h-4" />
              {hasUnread && (
                <span className="absolute top-1.5 right-1.5 w-2 h-2 rounded-full bg-emerald-500 ring-2 ring-white dark:ring-[#0B1220]" />
              )}
            </button>

            {notifOpen && (
              <div className="absolute right-0 mt-2 w-80 bg-white dark:bg-[#151F30] border border-slate-200 dark:border-slate-700/80 rounded-2xl shadow-xl shadow-slate-900/10 dark:shadow-black/50 overflow-hidden z-50 modal-enter">
                <div className="px-4 py-3 border-b border-slate-200 dark:border-slate-800 flex items-center justify-between">
                  <span className="text-xs font-semibold text-slate-900 dark:text-slate-50">
                    Live Updates
                  </span>
                  <span className="text-[10px] font-medium text-emerald-600 dark:text-emerald-400">
                    {isConnected ? 'Connected' : 'Offline mode'}
                  </span>
                </div>
                <div className="max-h-72 overflow-y-auto divide-y divide-slate-100 dark:divide-slate-800">
                  {activeBookingsCount > 0 && (
                    <button
                      type="button"
                      onClick={() => {
                        onTabChange('bookings');
                        setNotifOpen(false);
                      }}
                      className="w-full px-4 py-3 text-left hover:bg-slate-50 dark:hover:bg-slate-800/60 transition-colors cursor-pointer"
                    >
                      <div className="text-xs font-semibold text-emerald-700 dark:text-emerald-400">
                        {activeBookingsCount} Active Slot Booking{activeBookingsCount > 1 ? 's' : ''}
                      </div>
                      <div className="text-[11px] text-slate-500 dark:text-slate-400 mt-0.5">
                        Tap to view your charger PINs and directions.
                      </div>
                    </button>
                  )}
                  {recentCheckins.length === 0 ? (
                    <div className="px-4 py-6 text-center text-xs text-slate-500 dark:text-slate-400">
                      No recent live driver reports yet.
                    </div>
                  ) : (
                    recentCheckins.slice(0, 6).map((chk, idx) => (
                      <button
                        key={chk.id || idx}
                        type="button"
                        onClick={() => {
                          onSelectStationById?.(chk.stationId);
                          setNotifOpen(false);
                        }}
                        className="w-full px-4 py-2.5 text-left hover:bg-slate-50 dark:hover:bg-slate-800/60 transition-colors cursor-pointer"
                      >
                        <div className="text-xs font-medium text-slate-900 dark:text-slate-100 truncate">
                          {chk.userName} · <span className="text-emerald-600 dark:text-emerald-400">{chk.status}</span>
                        </div>
                        <div className="text-[11px] text-slate-500 dark:text-slate-400 truncate mt-0.5">
                          {chk.stationName || 'Charging Hub'}
                          {chk.note ? ` — "${chk.note}"` : ''}
                        </div>
                      </button>
                    ))
                  )}
                </div>
              </div>
            )}
          </div>

          {/* Light / Dark Mode Toggle */}
          <button
            type="button"
            onClick={toggleTheme}
            className="p-2 rounded-full text-slate-600 dark:text-amber-300 hover:bg-slate-100 dark:hover:bg-slate-800 border border-slate-200/80 dark:border-slate-700/80 transition-all cursor-pointer"
            title={isDark ? 'Switch to Light Mode' : 'Switch to Dark Mode'}
            aria-label="Toggle color theme"
          >
            {isDark ? <Sun className="w-4 h-4" /> : <Moon className="w-4 h-4" />}
          </button>

          {/* User Profile / Login */}
          {user ? (
            <button
              type="button"
              onClick={onOpenAuth}
              className="flex items-center gap-2 pl-1 pr-2.5 py-1 rounded-full bg-slate-100/90 dark:bg-[#151F30] border border-slate-200 dark:border-slate-700/80 hover:border-emerald-400 dark:hover:border-emerald-500 transition-colors cursor-pointer"
            >
              <div className="w-7 h-7 rounded-full bg-gradient-to-br from-[#059669] to-[#06B6D4] flex items-center justify-center font-bold text-xs text-white shrink-0">
                {user.name.charAt(0).toUpperCase()}
              </div>
              <div className="text-left hidden sm:block leading-tight">
                <div className="text-xs font-semibold text-slate-900 dark:text-slate-50 max-w-[96px] truncate">
                  {user.name}
                </div>
                <div className="text-[10px] font-medium text-[#059669] dark:text-[#10B981]">
                  {user.xp} XP
                </div>
              </div>
            </button>
          ) : (
            <button
              type="button"
              onClick={onOpenAuth}
              className="px-4 py-1.5 rounded-full bg-gradient-to-r from-[#059669] to-[#06B6D4] text-white font-semibold text-xs shadow-sm hover:opacity-95 transition-opacity cursor-pointer"
            >
              Sign in
            </button>
          )}
        </div>
      </div>
    </header>
  );
};
