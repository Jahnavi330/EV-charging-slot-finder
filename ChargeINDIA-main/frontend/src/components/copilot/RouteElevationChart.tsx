import React from 'react';
import { BatteryProfilePoint } from '../../types';

interface RouteElevationChartProps {
  points: BatteryProfilePoint[];
}

export const RouteElevationChart: React.FC<RouteElevationChartProps> = ({ points }) => {
  if (!points || points.length === 0) return null;

  const maxDist = Math.max(...points.map((p) => p.distanceKm), 100);

  return (
    <div className="w-full space-y-2">
      <div className="flex items-center justify-between text-xs font-mono text-slate-600">
        <span className="flex items-center gap-1.5">
          <span className="w-2.5 h-2.5 rounded-full bg-emerald-500" />
          <span>PROJECTED BATTERY SOC (%) OVER TRIP</span>
        </span>
        <span className="flex items-center gap-1.5">
          <span className="w-2.5 h-2.5 rounded-full bg-sky-500" />
          <span>GHAT ELEVATION (M)</span>
        </span>
      </div>

      <div className="relative h-40 bg-slate-50 border border-slate-200 rounded-2xl p-4 flex items-end">
        
        {/* SVG Curve Graph */}
        <svg viewBox="0 0 500 120" className="w-full h-full overflow-visible">
          <defs>
            <linearGradient id="socGrad" x1="0%" y1="0%" x2="0%" y2="100%">
              <stop offset="0%" stopColor="#39FF88" stopOpacity="0.4" />
              <stop offset="100%" stopColor="#39FF88" stopOpacity="0.0" />
            </linearGradient>
            <linearGradient id="elevGrad" x1="0%" y1="0%" x2="0%" y2="100%">
              <stop offset="0%" stopColor="#00D4FF" stopOpacity="0.25" />
              <stop offset="100%" stopColor="#00D4FF" stopOpacity="0.0" />
            </linearGradient>
          </defs>

          {/* Elevation Area Fill */}
          <path
            d={`
              M 0 120
              ${points
                .map((p, i) => {
                  const x = (p.distanceKm / maxDist) * 500;
                  const y = 120 - ((p.elevationMeters - 400) / 600) * 80;
                  return `L ${x} ${Math.max(20, Math.min(115, y))}`;
                })
                .join(' ')}
              L 500 120 Z
            `}
            fill="url(#elevGrad)"
          />

          {/* SoC Battery Line */}
          <path
            d={`
              ${points
                .map((p, i) => {
                  const x = (p.distanceKm / maxDist) * 500;
                  const y = 120 - (p.socPercent / 100) * 110;
                  return `${i === 0 ? 'M' : 'L'} ${x} ${y}`;
                })
                .join(' ')}
            `}
            fill="none"
            stroke="#059669"
            strokeWidth="3"
            strokeLinecap="round"
          />

          {/* Dots on Key Milestones */}
          {points.map((p, idx) => {
            const x = (p.distanceKm / maxDist) * 500;
            const y = 120 - (p.socPercent / 100) * 110;
            return (
              <g key={idx}>
                <circle
                  cx={x}
                  cy={y}
                  r={p.isChargingStop ? 6 : 4}
                  fill={p.isChargingStop ? '#0284C7' : '#059669'}
                  stroke="#FFFFFF"
                  strokeWidth="2"
                />
                {p.isChargingStop && (
                  <text
                    x={x}
                    y={y - 10}
                    textAnchor="middle"
                    fill="#0369A1"
                    fontSize="10"
                    fontFamily="monospace"
                    fontWeight="bold"
                  >
                    ⚡ Fast Charge Stop
                  </text>
                )}
              </g>
            );
          })}
        </svg>

        {/* Milestone Labels */}
        <div className="absolute bottom-2 left-4 right-4 flex justify-between text-[10px] text-slate-500 font-mono pointer-events-none">
          <span>0 km (Start)</span>
          <span>{Math.round(maxDist / 2)} km</span>
          <span>{Math.round(maxDist)} km (Destination)</span>
        </div>
      </div>
    </div>
  );
};
