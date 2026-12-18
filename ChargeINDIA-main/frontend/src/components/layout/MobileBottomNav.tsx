import React from 'react';
import { Compass, Map, CalendarCheck, Bot, LayoutDashboard } from 'lucide-react';
import { ActiveTab } from './Navbar';

interface MobileBottomNavProps {
  activeTab: ActiveTab;
  onTabChange: (tab: ActiveTab) => void;
  onJumpToMap: () => void;
  activeBookingsCount?: number;
}

export const MobileBottomNav: React.FC<MobileBottomNavProps> = ({
  activeTab,
  onTabChange,
  onJumpToMap,
  activeBookingsCount = 0
}) => {
  const items = [
    {
      id: 'explore',
      label: 'Explore',
      icon: Compass,
      active: activeTab === 'map',
      onClick: () => {
        onTabChange('map');
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }
    },
    {
      id: 'map',
      label: 'Map',
      icon: Map,
      active: false,
      onClick: onJumpToMap
    },
    {
      id: 'bookings',
      label: 'Bookings',
      icon: CalendarCheck,
      active: activeTab === 'bookings',
      badge: activeBookingsCount,
      onClick: () => onTabChange('bookings')
    },
    {
      id: 'copilot',
      label: 'Copilot',
      icon: Bot,
      active: activeTab === 'copilot',
      onClick: () => onTabChange('copilot')
    },
    {
      id: 'savings',
      label: 'Dashboard',
      icon: LayoutDashboard,
      active: activeTab === 'savings' || activeTab === 'simulator' || activeTab === 'community',
      onClick: () => onTabChange('savings')
    }
  ];

  return (
    <nav
      aria-label="Mobile navigation"
      className="lg:hidden fixed bottom-0 inset-x-0 z-40 bg-white/92 dark:bg-[#0B1220]/92 backdrop-blur-xl border-t border-slate-200 dark:border-slate-800 px-2 py-1.5"
    >
      <div className="grid grid-cols-5 gap-1 max-w-md mx-auto">
        {items.map((item) => {
          const Icon = item.icon;
          return (
            <button
              key={item.id}
              type="button"
              onClick={item.onClick}
              className={`relative flex flex-col items-center justify-center gap-0.5 py-1.5 rounded-xl text-[10px] font-semibold transition-colors cursor-pointer ${
                item.active
                  ? 'text-[#059669] dark:text-[#10B981] bg-emerald-50 dark:bg-emerald-500/15'
                  : 'text-slate-500 dark:text-slate-400'
              }`}
            >
              <Icon className="w-4 h-4" />
              <span>{item.label}</span>
              {item.badge !== undefined && item.badge > 0 && (
                <span className="absolute top-1 right-3 min-w-[16px] h-4 px-1 rounded-full bg-[#059669] text-white text-[9px] font-bold flex items-center justify-center">
                  {item.badge}
                </span>
              )}
            </button>
          );
        })}
      </div>
    </nav>
  );
};
