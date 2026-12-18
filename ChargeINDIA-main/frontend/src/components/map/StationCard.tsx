import React from 'react';
import {
  MapPin,
  Star,
  Clock,
  Navigation,
  CalendarCheck,
  Eye,
  CheckCircle2,
  Activity,
  AlertTriangle,
  Users,
  Zap
} from 'lucide-react';
import { Station } from '../../types';
import { getGoogleMapsDirUrl } from '../../utils/navigation';

interface StationCardProps {
  station: Station;
  isSelected: boolean;
  onSelect: (st: Station) => void;
  onViewDetails: (st: Station) => void;
  onOpenCheckin: (st: Station) => void;
  onBookSlot: (st: Station) => void;
  userLocation?: { lat: number; lng: number } | null;
}

export const StationCardSkeleton: React.FC = () => (
  <div className="p-4 rounded-2xl bg-white dark:bg-[#151F30] border border-[#E2E8F0] dark:border-slate-800 space-y-3">
    <div className="flex items-center justify-between gap-3">
      <div className="h-4 w-24 rounded-full skeleton-shimmer" />
      <div className="h-5 w-20 rounded-full skeleton-shimmer" />
    </div>
    <div className="space-y-2">
      <div className="h-5 w-3/4 rounded-lg skeleton-shimmer" />
      <div className="h-3.5 w-1/2 rounded-lg skeleton-shimmer" />
    </div>
    <div className="grid grid-cols-3 gap-2 pt-2 border-t border-slate-100 dark:border-slate-800">
      <div className="h-9 rounded-xl skeleton-shimmer" />
      <div className="h-9 rounded-xl skeleton-shimmer" />
      <div className="h-9 rounded-xl skeleton-shimmer" />
    </div>
    <div className="grid grid-cols-3 gap-2 pt-1">
      <div className="h-8 rounded-xl skeleton-shimmer" />
      <div className="h-8 rounded-xl skeleton-shimmer" />
      <div className="h-8 rounded-xl skeleton-shimmer" />
    </div>
  </div>
);

export const StationCard: React.FC<StationCardProps> = ({
  station,
  isSelected,
  onSelect,
  onViewDetails,
  onBookSlot,
  userLocation
}) => {
  const maxPower = Math.max(...station.connectors.map((c) => c.powerKw), 30);
  const minPrice = Math.min(...station.connectors.map((c) => c.pricePerKwh || 18));
  const primaryConnector = station.connectors[0]?.type || 'CCS2';
  const totalAvail = station.connectors.reduce((acc, c) => acc + (c.availableCount || 0), 0);
  const totalPorts = station.connectors.reduce((acc, c) => acc + (c.totalCount || 1), 0);
  const estChargeCost25Kwh = Math.round(minPrice * 25 + (station.connectors[0]?.flatParkingFee || 0));
  const isFresh = station.status.freshnessLabel === 'Fresh';

  const statusConfig = {
    FREE: {
      label: 'Available',
      icon: CheckCircle2,
      classes:
        'bg-emerald-50 dark:bg-emerald-500/15 text-[#16A34A] dark:text-emerald-400 border-emerald-200 dark:border-emerald-500/30'
    },
    OCCUPIED: {
      label: 'In Use',
      icon: Activity,
      classes:
        'bg-sky-50 dark:bg-sky-500/15 text-[#0EA5E9] dark:text-sky-400 border-sky-200 dark:border-sky-500/30'
    },
    QUEUE: {
      label: `Queue (${station.status.queueCount || 1})`,
      icon: Users,
      classes:
        'bg-amber-50 dark:bg-amber-500/15 text-[#D97706] dark:text-amber-400 border-amber-200 dark:border-amber-500/30'
    },
    SLOW: {
      label: 'Queue / Slow',
      icon: Users,
      classes:
        'bg-amber-50 dark:bg-amber-500/15 text-[#D97706] dark:text-amber-400 border-amber-200 dark:border-amber-500/30'
    },
    BROKEN: {
      label: 'Offline',
      icon: AlertTriangle,
      classes:
        'bg-rose-50 dark:bg-rose-500/15 text-[#F43F5E] dark:text-rose-400 border-rose-200 dark:border-rose-500/30'
    },
    ICED: {
      label: 'Offline',
      icon: AlertTriangle,
      classes:
        'bg-rose-50 dark:bg-rose-500/15 text-[#F43F5E] dark:text-rose-400 border-rose-200 dark:border-rose-500/30'
    }
  };

  const status = statusConfig[station.status.state] || statusConfig.FREE;
  const StatusIcon = status.icon;
  const queueText =
    station.status.queueCount && station.status.queueCount > 0
      ? `${station.status.queueCount} waiting`
      : 'No queue';

  const googleMapsUrl = getGoogleMapsDirUrl(
    station.location.coordinates[1],
    station.location.coordinates[0],
    userLocation
  );

  return (
    <article
      onClick={() => onSelect(station)}
      className={`glass-card p-4 rounded-2xl cursor-pointer space-y-3 ${
        isSelected
          ? 'ring-2 ring-[#059669]/35 border-[#059669] dark:border-[#10B981]'
          : ''
      }`}
    >
      {/* Top Row: Provider + Status Badge */}
      <div className="flex items-center justify-between gap-2">
        <div className="flex items-center gap-2 min-w-0">
          <span className="px-2.5 py-0.5 rounded-full text-[11px] font-semibold bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300 truncate">
            {station.operator}
          </span>
          <span className="inline-flex items-center gap-0.5 text-[11px] font-semibold text-amber-600 dark:text-amber-400 shrink-0">
            <Star className="w-3.5 h-3.5 fill-amber-400 text-amber-400" />
            <span className="text-slate-800 dark:text-slate-100">{station.rating.toFixed(1)}</span>
            <span className="text-slate-400 font-normal">({station.reviewCount})</span>
          </span>
        </div>

        <span
          className={`px-2.5 py-0.5 rounded-full text-[11px] font-semibold border inline-flex items-center gap-1 shrink-0 ${status.classes}`}
        >
          {isFresh && <span className="w-1.5 h-1.5 rounded-full bg-current animate-ping" />}
          <StatusIcon className="w-3 h-3" />
          <span>{status.label}</span>
        </span>
      </div>

      {/* Name & Meta */}
      <div className="space-y-1">
        <div className="flex items-start justify-between gap-2">
          <h3 className="font-bold text-[15px] text-[#0F172A] dark:text-[#F8FAFC] leading-snug line-clamp-1">
            {station.name}
          </h3>
          {station.distanceKm !== undefined && (
            <span className="inline-flex items-center gap-0.5 text-[11px] font-semibold text-[#059669] dark:text-[#10B981] shrink-0">
              <MapPin className="w-3 h-3" />
              {station.distanceKm} km
            </span>
          )}
        </div>

        <div className="flex items-center gap-2 text-xs text-[#64748B] dark:text-slate-400 flex-wrap">
          <span className="inline-flex items-center gap-1">
            <Clock className="w-3 h-3" /> {station.operatingHours}
          </span>
          <span>&bull;</span>
          <span className={station.status.queueCount > 0 ? 'text-amber-600 dark:text-amber-400 font-medium' : ''}>
            {queueText}
          </span>
          <span>&bull;</span>
          <span>{primaryConnector}</span>
        </div>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-3 gap-2 p-2.5 rounded-xl bg-slate-50 dark:bg-[#0B1220]/70 border border-slate-100 dark:border-slate-800/80 text-xs">
        <div>
          <span className="text-[10px] font-medium uppercase tracking-wide text-slate-400 block">
            Power / Ports
          </span>
          <span className="font-bold text-slate-900 dark:text-slate-100 inline-flex items-center gap-0.5">
            <Zap className="w-3 h-3 text-[#059669] dark:text-[#10B981]" />
            {maxPower} kW
          </span>
          <span className="block text-[11px] text-slate-500 dark:text-slate-400">
            {totalAvail}/{totalPorts} free
          </span>
        </div>

        <div>
          <span className="text-[10px] font-medium uppercase tracking-wide text-slate-400 block">
            Tariff
          </span>
          <span className="font-bold text-[#059669] dark:text-[#10B981]">
            ₹{minPrice}/kWh
          </span>
          <span className="block text-[11px] text-slate-500 dark:text-slate-400">
            {station.effectiveCostPerKm !== undefined
              ? `₹${station.effectiveCostPerKm}/km`
              : 'Live rate'}
          </span>
        </div>

        <div className="text-right">
          <span className="text-[10px] font-medium uppercase tracking-wide text-slate-400 block">
            Est. 25 kWh
          </span>
          <span className="font-bold text-slate-900 dark:text-slate-100">
            ₹{estChargeCost25Kwh}
          </span>
          <span className="block text-[11px] text-slate-500 dark:text-slate-400">
            {Math.round(station.status.freshnessScore)}% fresh
          </span>
        </div>
      </div>

      {/* 3 Action Buttons */}
      <div className="grid grid-cols-3 gap-2 pt-0.5">
        <button
          type="button"
          onClick={(e) => {
            e.stopPropagation();
            onBookSlot(station);
          }}
          className="py-2 px-2 rounded-xl bg-gradient-to-r from-[#059669] to-[#06B6D4] text-white text-xs font-semibold flex items-center justify-center gap-1 shadow-sm hover:opacity-95 active:scale-[0.98] transition-all cursor-pointer"
        >
          <CalendarCheck className="w-3.5 h-3.5 shrink-0" />
          <span className="truncate">Book Slot</span>
        </button>

        <a
          href={googleMapsUrl}
          target="_blank"
          rel="noopener noreferrer"
          onClick={(e) => e.stopPropagation()}
          className="py-2 px-2 rounded-xl bg-slate-100 dark:bg-slate-800 hover:bg-sky-50 dark:hover:bg-sky-500/20 text-slate-700 dark:text-slate-200 hover:text-[#0EA5E9] border border-slate-200/80 dark:border-slate-700 text-xs font-semibold flex items-center justify-center gap-1 transition-colors"
        >
          <Navigation className="w-3.5 h-3.5 shrink-0" />
          <span className="truncate">Directions</span>
        </a>

        <button
          type="button"
          onClick={(e) => {
            e.stopPropagation();
            onViewDetails(station);
          }}
          className="py-2 px-2 rounded-xl bg-white dark:bg-[#151F30] hover:bg-slate-50 dark:hover:bg-slate-800 text-slate-700 dark:text-slate-200 border border-slate-200 dark:border-slate-700 text-xs font-semibold flex items-center justify-center gap-1 transition-colors cursor-pointer"
        >
          <Eye className="w-3.5 h-3.5 shrink-0" />
          <span className="truncate">Details</span>
        </button>
      </div>
    </article>
  );
};
