import React, { useEffect, useState } from 'react';
import { Checkin } from '../../types';
import { checkinApi } from '../../services/api';
import { useLiveSocket } from '../../context/LiveSocketContext';

interface LiveStatusTickerProps {
  onSelectStationById?: (stationId: string) => void;
  onCheckinsLoaded?: (items: Checkin[]) => void;
}

export const LiveStatusTicker: React.FC<LiveStatusTickerProps> = ({
  onSelectStationById,
  onCheckinsLoaded
}) => {
  const [checkins, setCheckins] = useState<Checkin[]>([]);
  const { latestCheckin } = useLiveSocket();

  useEffect(() => {
    checkinApi.getRecentCheckins().then((data) => {
      if (data && data.length > 0) {
        setCheckins(data);
        onCheckinsLoaded?.(data);
      }
    });
  }, []);

  useEffect(() => {
    if (latestCheckin) {
      setCheckins((prev) => {
        const next = [latestCheckin, ...prev.slice(0, 14)];
        onCheckinsLoaded?.(next);
        return next;
      });
    }
  }, [latestCheckin]);

  if (checkins.length === 0) return null;

  return (
    <div className="w-full bg-white/75 dark:bg-[#0F172A]/80 border-b border-slate-200/80 dark:border-slate-800/80 py-2 px-4 overflow-hidden backdrop-blur-md">
      <div className="max-w-[1440px] mx-auto flex items-center gap-3">
        <div className="flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-emerald-50 dark:bg-emerald-500/15 border border-emerald-200 dark:border-emerald-500/30 text-[10px] font-semibold tracking-wide text-[#059669] dark:text-[#10B981] shrink-0 uppercase">
          <span className="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-ping" />
          <span>Live Feed</span>
        </div>

        <div className="flex items-center gap-5 overflow-x-auto no-scrollbar text-xs">
          {checkins.map((chk, i) => {
            const dotClass =
              chk.status === 'FREE'
                ? 'bg-[#16A34A]'
                : chk.status === 'QUEUE' || chk.status === 'SLOW'
                ? 'bg-[#F59E0B]'
                : chk.status === 'OCCUPIED'
                ? 'bg-[#0EA5E9]'
                : 'bg-[#F43F5E]';
            const statusLabel =
              chk.status === 'FREE'
                ? 'Available'
                : chk.status === 'QUEUE'
                ? `Queue (${chk.queueCount})`
                : chk.status === 'OCCUPIED'
                ? 'In Use'
                : chk.status === 'SLOW'
                ? 'Slow'
                : 'Offline';

            return (
              <button
                key={chk.id || i}
                type="button"
                onClick={() => onSelectStationById?.(chk.stationId)}
                className="flex items-center gap-1.5 shrink-0 text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white cursor-pointer transition-colors"
              >
                <span className="font-semibold text-slate-800 dark:text-slate-200">{chk.userName}</span>
                <span className="text-slate-400">at</span>
                <span className="text-[#059669] dark:text-[#10B981] font-medium">
                  {chk.stationName || 'Charging Hub'}
                </span>
                <span className="inline-flex items-center gap-1 px-1.5 py-0.5 rounded-full bg-slate-100 dark:bg-slate-800 text-[10px] font-medium text-slate-700 dark:text-slate-300">
                  <span className={`w-1.5 h-1.5 rounded-full ${dotClass}`} />
                  {statusLabel}
                </span>
              </button>
            );
          })}
        </div>
      </div>
    </div>
  );
};
