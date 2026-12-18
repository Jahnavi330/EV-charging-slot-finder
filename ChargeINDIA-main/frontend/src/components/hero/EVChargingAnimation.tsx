import React, { useEffect, useState } from 'react';

export const EVChargingAnimation: React.FC = () => {
  const [batteryPercent, setBatteryPercent] = useState(12);
  const [isPluggedIn, setIsPluggedIn] = useState(true);
  const [isFullFlash, setIsFullFlash] = useState(false);
  const [chargingSpeedKw, setChargingSpeedKw] = useState(58.4);

  useEffect(() => {
    let interval: any;
    let cycleTimeout: any;

    const runLoop = () => {
      setBatteryPercent(14);
      setIsPluggedIn(true);
      setIsFullFlash(false);

      interval = setInterval(() => {
        setBatteryPercent((prev) => {
          if (prev >= 98) {
            clearInterval(interval);
            setIsFullFlash(true);
            setChargingSpeedKw(0);

            // Hold on 100% flash for 1.8s then reset
            cycleTimeout = setTimeout(() => {
              setIsFullFlash(false);
              setBatteryPercent(14);
              setChargingSpeedKw(58.4);
              runLoop();
            }, 2000);
            return 100;
          }
          // Slight speed fluctuation for realism
          setChargingSpeedKw((60 + Math.sin(prev / 10) * 4));
          return prev + 2;
        });
      }, 90);
    };

    runLoop();

    return () => {
      clearInterval(interval);
      clearTimeout(cycleTimeout);
    };
  }, []);

  return (
    <div className="relative w-full max-w-2xl mx-auto h-80 sm:h-96 flex items-center justify-center select-none overflow-hidden rounded-3xl bg-gradient-to-br from-white via-sky-50/70 to-emerald-50/70 border border-slate-200/90 p-4 shadow-xl shadow-slate-200/70">
      
      {/* Background Radial Glows */}
      <div className="absolute -top-20 -left-20 w-72 h-72 bg-sky-300/25 rounded-full blur-3xl pointer-events-none" />
      <div className="absolute -bottom-20 -right-20 w-72 h-72 bg-emerald-300/25 rounded-full blur-3xl pointer-events-none" />

      {/* Floating Sparks / Particles */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        {[...Array(12)].map((_, i) => (
          <div
            key={i}
            className="absolute w-1 h-1 rounded-full bg-[#39FF88] opacity-70 animate-pulse"
            style={{
              left: `${10 + (i * 7.5)}%`,
              top: `${15 + ((i * 17) % 70)}%`,
              animationDelay: `${i * 0.3}s`,
              animationDuration: `${1.5 + (i % 3) * 0.5}s`,
              boxShadow: '0 0 6px #39FF88'
            }}
          />
        ))}
      </div>

      {/* 100% Shockwave Flash Overlay */}
      {isFullFlash && (
        <div className="absolute inset-0 bg-radial from-[#39FF88]/40 via-transparent to-transparent animate-ping pointer-events-none z-30" />
      )}

      {/* Top Telemetry HUD */}
      <div className="absolute top-4 left-6 right-6 flex items-center justify-between text-xs font-mono text-slate-600 z-20">
        <div className="flex items-center gap-2">
          <span className="w-2 h-2 rounded-full bg-emerald-500 animate-ping" />
          <span className="text-emerald-700 font-bold tracking-wider">CHARGING ACTIVE</span>
          <span className="text-slate-300">|</span>
          <span>CCS2 DC FAST</span>
        </div>
        <div className="flex items-center gap-4">
          <div>
            <span className="text-slate-500">DELIVERING: </span>
            <span className="text-sky-600 font-bold">{chargingSpeedKw.toFixed(1)} kW</span>
          </div>
          <div className="bg-white border border-slate-200 px-2.5 py-1 rounded-full text-slate-800 shadow-sm">
            <span className="text-emerald-600 font-bold">{batteryPercent}%</span> SOC
          </div>
        </div>
      </div>

      {/* Main SVG Scene */}
      <svg
        viewBox="0 0 650 320"
        className="w-full h-full max-h-[300px] z-10 overflow-visible"
      >
        <defs>
          {/* Energy Gradient */}
          <linearGradient id="energyGlow" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stopColor="#00D4FF" />
            <stop offset="50%" stopColor="#39FF88" />
            <stop offset="100%" stopColor="#00D4FF" />
          </linearGradient>

          {/* Car Body Gradient */}
          <linearGradient id="carBodyGrad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stopColor="#1E2235" />
            <stop offset="50%" stopColor="#131624" />
            <stop offset="100%" stopColor="#0B0D16" />
          </linearGradient>

          {/* Underglow Filter */}
          <filter id="neonGlow" x="-20%" y="-20%" width="140%" height="140%">
            <feGaussianBlur stdDeviation="6" result="blur" />
            <feMerge>
              <feMergeNode in="blur" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
        </defs>

        {/* Ground Line with Grid Reflections */}
        <line x1="20" y1="260" x2="630" y2="260" stroke="rgba(100,116,139,0.28)" strokeWidth="2" strokeDasharray="6 4" />
        
        {/* Car Underglow */}
        <ellipse
          cx="420"
          cy="258"
          rx="170"
          ry="14"
          fill={isFullFlash ? '#39FF88' : '#00D4FF'}
          opacity={isFullFlash ? 0.8 : 0.45}
          filter="url(#neonGlow)"
          className="transition-all duration-300"
        />

        {/* --- CHARGING STATION PILLAR --- */}
        <g transform="translate(60, 90)">
          {/* Station Base & Pillar */}
          <rect x="0" y="0" width="46" height="170" rx="8" fill="#151722" stroke="rgba(255,255,255,0.2)" strokeWidth="2" />
          {/* Neon Side Accent */}
          <line x1="4" y1="20" x2="4" y2="150" stroke="#39FF88" strokeWidth="3" strokeLinecap="round" filter="url(#neonGlow)" />
          {/* Screen Display */}
          <rect x="8" y="16" width="30" height="42" rx="4" fill="#080A10" stroke="rgba(0,212,255,0.4)" strokeWidth="1" />
          {/* Bolt Icon inside screen */}
          <path d="M23 22 L17 38 L24 38 L21 52 L31 34 L24 34 Z" fill="#39FF88" filter="url(#neonGlow)" />
          {/* Cable Port Base */}
          <circle cx="36" cy="110" r="8" fill="#252A3C" stroke="#00D4FF" strokeWidth="2" />
        </g>

        {/* --- ANIMATED CHARGING CABLE --- */}
        <g>
          {/* Cable Background Path */}
          <path
            d="M 96 200 C 130 250, 200 255, 275 200"
            fill="none"
            stroke="#1D2232"
            strokeWidth="8"
            strokeLinecap="round"
          />

          {/* Flowing Energy Stream inside Cable */}
          <path
            d="M 96 200 C 130 250, 200 255, 275 200"
            fill="none"
            stroke="url(#energyGlow)"
            strokeWidth="5"
            strokeLinecap="round"
            className="animate-energy-flow"
            filter="url(#neonGlow)"
          />

          {/* Connection Plug Head at Car Charge Port */}
          <rect x="272" y="193" width="14" height="14" rx="3" fill="#00D4FF" filter="url(#neonGlow)" />
          {/* Spark Flash at Plug */}
          <circle cx="282" cy="200" r="5" fill="#39FF88" className="animate-ping" opacity="0.75" />
        </g>

        {/* --- CAR SILHOUETTE (Cyber-SUV Side Profile) --- */}
        <g transform="translate(250, 80)">
          
          {/* Car Main Body Shell */}
          <path
            d="
              M 25 125 
              L 45 65 
              L 120 40 
              L 230 40 
              L 295 75 
              L 350 95 
              L 360 125 
              L 350 145 
              L 320 145 
              A 32 32 0 0 0 256 145 
              L 120 145 
              A 32 32 0 0 0 56 145 
              L 25 145 
              Z
            "
            fill="url(#carBodyGrad)"
            stroke="rgba(255,255,255,0.25)"
            strokeWidth="2"
          />

          {/* Cabin Glass / Windows */}
          <path
            d="
              M 70 65 
              L 125 45 
              L 175 45 
              L 175 75 
              L 65 75 
              Z
            "
            fill="#0B132B"
            stroke="rgba(0,212,255,0.4)"
            strokeWidth="1.5"
          />
          <path
            d="
              M 185 45 
              L 225 45 
              L 275 75 
              L 185 75 
              Z
            "
            fill="#0B132B"
            stroke="rgba(0,212,255,0.4)"
            strokeWidth="1.5"
          />

          {/* Sleek Aerodynamic Body Character Line */}
          <path
            d="M 35 105 Q 180 90 345 108"
            fill="none"
            stroke="rgba(57,255,136,0.5)"
            strokeWidth="2"
            filter="url(#neonGlow)"
          />

          {/* Front Headlights (Pulsing / Flash on 100%) */}
          <polygon
            points="340,105 358,110 348,118"
            fill={isFullFlash ? '#39FF88' : '#00D4FF'}
            filter="url(#neonGlow)"
            className={isFullFlash ? 'animate-pulse' : ''}
          />
          {/* Headlight Projection Light Beam */}
          <polygon
            points="358,110 420,95 420,135 348,118"
            fill="url(#energyGlow)"
            opacity={isFullFlash ? 0.6 : 0.2}
          />

          {/* Rear Taillight Strip */}
          <line x1="26" y1="110" x2="38" y2="108" stroke="#FF455B" strokeWidth="4" strokeLinecap="round" filter="url(#neonGlow)" />

          {/* --- INTEGRATED BATTERY PACK VISUALIZER (Under Floorboard) --- */}
          <g transform="translate(95, 120)">
            {/* Battery Casing */}
            <rect x="0" y="0" width="130" height="18" rx="4" fill="#0D0F18" stroke="rgba(255,255,255,0.3)" strokeWidth="1.5" />
            
            {/* Dynamic Battery Fill Bar */}
            <rect
              x="2"
              y="2"
              width={Math.max(4, (126 * (batteryPercent / 100)))}
              height="14"
              rx="3"
              fill={batteryPercent > 80 ? '#39FF88' : (batteryPercent > 30 ? '#00D4FF' : '#FFB800')}
              filter="url(#neonGlow)"
              className="transition-all duration-100 ease-linear"
            />

            {/* Battery Cells Segment Dividers */}
            <line x1="25" y1="2" x2="25" y2="16" stroke="rgba(0,0,0,0.5)" strokeWidth="1.5" />
            <line x1="50" y1="2" x2="50" y2="16" stroke="rgba(0,0,0,0.5)" strokeWidth="1.5" />
            <line x1="75" y1="2" x2="75" y2="16" stroke="rgba(0,0,0,0.5)" strokeWidth="1.5" />
            <line x1="100" y1="2" x2="100" y2="16" stroke="rgba(0,0,0,0.5)" strokeWidth="1.5" />

            {/* Energy Bolt inside Battery Pack */}
            <path d="M 60 4 L 56 10 L 62 10 L 59 15 L 67 8 L 61 8 Z" fill="#FFFFFF" opacity="0.8" />
          </g>

          {/* --- WHEELS (Alloy Rims with Neon Rim Ring) --- */}
          {/* Rear Wheel */}
          <g transform="translate(88, 145)">
            <circle cx="0" cy="0" r="26" fill="#10131D" stroke="#2D3348" strokeWidth="4" />
            <circle cx="0" cy="0" r="18" fill="#181B26" stroke="#00D4FF" strokeWidth="1.5" opacity="0.7" />
            <circle cx="0" cy="0" r="6" fill="#39FF88" filter="url(#neonGlow)" />
            {/* Spokes */}
            <line x1="-15" y1="0" x2="15" y2="0" stroke="#4A526E" strokeWidth="2" />
            <line x1="0" y1="-15" x2="0" y2="15" stroke="#4A526E" strokeWidth="2" />
          </g>

          {/* Front Wheel */}
          <g transform="translate(288, 145)">
            <circle cx="0" cy="0" r="26" fill="#10131D" stroke="#2D3348" strokeWidth="4" />
            <circle cx="0" cy="0" r="18" fill="#181B26" stroke="#00D4FF" strokeWidth="1.5" opacity="0.7" />
            <circle cx="0" cy="0" r="6" fill="#39FF88" filter="url(#neonGlow)" />
            {/* Spokes */}
            <line x1="-15" y1="0" x2="15" y2="0" stroke="#4A526E" strokeWidth="2" />
            <line x1="0" y1="-15" x2="0" y2="15" stroke="#4A526E" strokeWidth="2" />
          </g>

        </g>
      </svg>

      {/* Bottom Live Battery Gauge readout */}
      <div className="absolute bottom-3 left-6 right-6 flex items-center justify-between bg-white/90 border border-slate-200 px-4 py-2 rounded-xl text-xs z-20 shadow-sm">
        <div className="flex items-center gap-3">
          <div className="w-24 bg-slate-200 h-2 rounded-full overflow-hidden">
            <div
              className={`h-full transition-all duration-100 ${
                batteryPercent > 80 ? 'bg-emerald-500' : (batteryPercent > 30 ? 'bg-sky-500' : 'bg-amber-500')
              }`}
              style={{ width: `${batteryPercent}%` }}
            />
          </div>
          <span className="font-mono text-slate-700 font-semibold">{batteryPercent}% Charged</span>
        </div>
        <div className="text-slate-500 font-mono">
          Est. Range: <span className="text-emerald-600 font-bold">{Math.round((batteryPercent / 100) * 285)} km</span>
        </div>
      </div>
    </div>
  );
};
