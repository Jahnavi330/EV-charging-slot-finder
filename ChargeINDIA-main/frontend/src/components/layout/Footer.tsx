import React from 'react';
import { Zap } from 'lucide-react';

export const Footer: React.FC = () => {
  return (
    <footer className="w-full bg-white dark:bg-[#0B1220] border-t border-slate-200 dark:border-slate-800 mt-14 pt-10 pb-24 lg:pb-8 px-4 sm:px-6 lg:px-8 text-slate-600 dark:text-slate-400 text-xs transition-colors">
      <div className="max-w-[1440px] mx-auto grid grid-cols-1 md:grid-cols-4 gap-8 mb-8">
        <div className="space-y-3 md:col-span-2">
          <div className="flex items-center gap-2">
            <div className="w-7 h-7 rounded-lg bg-gradient-to-br from-[#059669] to-[#06B6D4] flex items-center justify-center">
              <Zap className="w-4 h-4 text-white fill-white" />
            </div>
            <span className="text-base font-bold text-slate-900 dark:text-slate-50">
              Charge<span className="text-[#059669] dark:text-[#10B981]">India</span>
            </span>
          </div>
          <p className="text-slate-500 dark:text-slate-400 max-w-md leading-relaxed">
            Real-time EV charging discovery, slot reservations, Mapbox visualization, and Google Maps turn-by-turn navigation built for Indian EV drivers.
          </p>
        </div>

        <div className="space-y-2">
          <div className="font-semibold text-slate-900 dark:text-slate-100 uppercase tracking-wider text-[11px] mb-2">
            Platform
          </div>
          <div><a href="#stations-map-view" className="hover:text-[#059669] dark:hover:text-[#10B981] transition-colors">Live Station Map</a></div>
          <div className="text-slate-500 dark:text-slate-400">Charging Slot Bookings</div>
          <div className="text-slate-500 dark:text-slate-400">Range Anxiety Copilot</div>
          <div className="text-slate-500 dark:text-slate-400">EV Savings Calculator</div>
        </div>

        <div className="space-y-2">
          <div className="font-semibold text-slate-900 dark:text-slate-100 uppercase tracking-wider text-[11px] mb-2">
            Connectors
          </div>
          <div className="text-slate-500 dark:text-slate-400">CCS2 Fast DC (30–150 kW)</div>
          <div className="text-slate-500 dark:text-slate-400">Type 2 AC (7.4–22 kW)</div>
          <div className="text-slate-500 dark:text-slate-400">Bharat DC-001 &amp; GB/T</div>
          <div className="text-slate-500 dark:text-slate-400">Ather Grid &amp; 15A Socket</div>
        </div>
      </div>

      <div className="max-w-[1440px] mx-auto pt-5 border-t border-slate-200 dark:border-slate-800 flex flex-col sm:flex-row items-center justify-between gap-2 text-[11px] text-slate-500">
        <div>&copy; {new Date().getFullYear()} ChargeIndia. All rights reserved.</div>
        <div>Mapbox &bull; Google Maps Directions &bull; Live Community Status</div>
      </div>
    </footer>
  );
};
