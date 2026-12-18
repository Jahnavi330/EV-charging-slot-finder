import React, { useState, useEffect } from 'react';
import { 
  Bot, 
  Zap, 
  MapPin, 
  ArrowRight, 
  Thermometer, 
  Wind, 
  ShieldAlert, 
  CheckCircle, 
  Clock, 
  Car, 
  Activity, 
  Sparkles,
  RefreshCw,
  Sliders,
  Navigation
} from 'lucide-react';
import { RangeCopilotResponse, Station } from '../../types';
import { copilotApi } from '../../services/api';
import { RouteElevationChart } from './RouteElevationChart';
import { getGoogleMapsDirUrl, getGoogleMapsRouteUrl } from '../../utils/navigation';

interface RangeCopilotProps {
  onSelectStation?: (st: Station) => void;
}

const POPULAR_ROUTES = [
  {
    name: 'Bengaluru → Mysuru Expressway',
    startName: 'Bengaluru (MG Road)',
    startLat: 12.9716,
    startLng: 77.5946,
    destName: 'Mysuru Palace',
    destLat: 12.3052,
    destLng: 76.6552
  },
  {
    name: 'Mumbai → Pune (Via Ghats)',
    startName: 'Mumbai (BKC)',
    startLat: 19.0657,
    startLng: 72.8682,
    destName: 'Pune (Hinjewadi)',
    destLat: 18.5913,
    destLng: 73.7389
  },
  {
    name: 'Delhi NCR → Jaipur (NH48)',
    startName: 'Delhi (Cyber City)',
    startLat: 28.4908,
    startLng: 77.0898,
    destName: 'Jaipur (Hawa Mahal)',
    destLat: 26.9239,
    destLng: 75.8267
  },
  {
    name: 'Hyderabad → Vijayawada (NH65)',
    startName: 'Hyderabad (Hitec City)',
    startLat: 17.4504,
    startLng: 78.3808,
    destName: 'Vijayawada (Benz Circle)',
    destLat: 16.5062,
    destLng: 80.6480
  }
];

export const RangeCopilot: React.FC<RangeCopilotProps> = ({ onSelectStation }) => {
  const [vehicles, setVehicles] = useState<any[]>([]);
  const [selectedVehicle, setSelectedVehicle] = useState('Tata Nexon EV Max');
  const [selectedRouteIdx, setSelectedRouteIdx] = useState(0);
  const [batteryPercent, setBatteryPercent] = useState(78);
  const [acMode, setAcMode] = useState('Medium (22°C)');
  const [trafficLevel, setTrafficLevel] = useState('Moderate');
  const [drivingStyle, setDrivingStyle] = useState('Balanced');
  const [monsoonRain, setMonsoonRain] = useState(false);
  const [terrainType, setTerrainType] = useState('Mixed / Ghats');
  const [payloadKg, setPayloadKg] = useState(160);

  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<RangeCopilotResponse | null>(null);

  useEffect(() => {
    copilotApi.getVehicles().then((data) => {
      if (data && data.length > 0) setVehicles(data);
    });
  }, []);

  const handleCalculate = async () => {
    setLoading(true);
    const route = POPULAR_ROUTES[selectedRouteIdx];
    try {
      const res = await copilotApi.calculateRangeCopilot({
        startName: route.startName,
        startLat: route.startLat,
        startLng: route.startLng,
        destName: route.destName,
        destLat: route.destLat,
        destLng: route.destLng,
        evModel: selectedVehicle,
        batteryCapacityKwh: 40.5,
        currentBatteryPercent: batteryPercent,
        acMode,
        trafficLevel,
        passengersAndLuggageKg: payloadKg,
        drivingStyle,
        monsoonRain,
        terrainType
      });
      setResult(res);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    handleCalculate();
  }, [selectedRouteIdx, selectedVehicle, batteryPercent, acMode, trafficLevel, drivingStyle, monsoonRain, terrainType, payloadKg]);

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8 animate-in fade-in">
      
      {/* Section Header */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-200 pb-6">
        <div>
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-50 border border-emerald-200 text-emerald-700 text-xs font-mono font-semibold mb-2">
            <Bot className="w-3.5 h-3.5" />
            <span>AI-POWERED TRIP &amp; RANGE ASSISTANT</span>
          </div>
          <h2 className="text-3xl sm:text-4xl font-black font-display text-slate-900">
            Range Anxiety <span className="text-transparent bg-clip-text bg-gradient-to-r from-emerald-600 to-sky-600">Copilot</span>
          </h2>
          <p className="text-sm text-slate-600 mt-1 max-w-2xl">
            Simulates real-world Indian road physics: extreme heat, AC consumption, Western Ghats elevation, and bumper-to-bumper traffic — with 1-click Google Maps route navigation.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2.5">
          {(() => {
            const route = POPULAR_ROUTES[selectedRouteIdx];
            const waypoints = (result?.recommendedStops || []).map((s) => ({
              lat: s.station.location.coordinates[1],
              lng: s.station.location.coordinates[0]
            }));
            const fullRouteUrl = getGoogleMapsRouteUrl(
              route.startLat,
              route.startLng,
              route.destLat,
              route.destLng,
              waypoints
            );
            return (
              <a
                href={fullRouteUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="px-4 py-3 rounded-2xl bg-sky-50 hover:bg-sky-500 text-sky-700 hover:text-white border border-sky-200 font-bold text-sm flex items-center gap-2 transition-all cursor-pointer shadow-sm"
              >
                <Navigation className="w-4 h-4" />
                <span>Navigate Route in Google Maps</span>
              </a>
            );
          })()}

          <button
            onClick={handleCalculate}
            disabled={loading}
            className="px-5 py-3 rounded-2xl bg-gradient-to-r from-emerald-500 to-sky-500 text-white font-bold text-sm shadow-md flex items-center justify-center gap-2 transition-all hover:scale-[1.02] active:scale-95 cursor-pointer disabled:opacity-50"
          >
            <RefreshCw className={`w-4 h-4 ${loading ? 'animate-spin' : ''}`} />
            <span>Recalculate</span>
          </button>
        </div>
      </div>

      {/* Main Grid: Inputs Panel on Left, AI Verdict & Stops on Right */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        
        {/* Left Column: Trip & Indian Parameters Form */}
        <div className="lg:col-span-5 space-y-6">
          
          <div className="glass-panel p-6 rounded-3xl space-y-5">
            <h3 className="font-bold text-base text-slate-900 flex items-center gap-2">
              <Sliders className="w-4 h-4 text-emerald-600" /> Trip &amp; Vehicle Parameters
            </h3>

            {/* EV Model Selector */}
            <div>
              <label className="text-xs font-mono text-slate-500 block mb-2">SELECT YOUR EV MODEL</label>
              <select
                value={selectedVehicle}
                onChange={(e) => setSelectedVehicle(e.target.value)}
                className="w-full bg-slate-50 border border-slate-200 focus:border-emerald-500 rounded-xl px-3.5 py-2.5 text-sm text-slate-900 focus:outline-none"
              >
                <option value="Tata Nexon EV Max">Tata Nexon EV Max (40.5 kWh, CCS2)</option>
                <option value="Tata Curvv EV (55kWh)">Tata Curvv EV (55 kWh, 70kW DC)</option>
                <option value="Tata Punch EV (35kWh)">Tata Punch EV (35 kWh, CCS2)</option>
                <option value="Tata Tiago EV (24kWh)">Tata Tiago EV (24 kWh, CCS2)</option>
                <option value="Mahindra XUV400 (39.4kWh)">Mahindra XUV400 (39.4 kWh, CCS2)</option>
                <option value="MG ZS EV (50.3kWh)">MG ZS EV (50.3 kWh, CCS2)</option>
                <option value="Hyundai Ioniq 5 (72.6kWh)">Hyundai Ioniq 5 (72.6 kWh, 150kW DC)</option>
                <option value="BYD Atto 3 (60.48kWh)">BYD Atto 3 (60.48 kWh, CCS2)</option>
                <option value="Ather 450X (3.7kWh)">Ather 450X (3.7 kWh 2W Scooter)</option>
                <option value="Ola S1 Pro Gen 2 (4kWh)">Ola S1 Pro (4 kWh 2W Scooter)</option>
              </select>
            </div>

            {/* Highway Route Selector */}
            <div>
              <label className="text-xs font-mono text-slate-500 block mb-2">POPULAR INTERCITY HIGHWAYS</label>
              <div className="grid grid-cols-1 gap-2">
                {POPULAR_ROUTES.map((route, idx) => (
                  <button
                    key={idx}
                    type="button"
                    onClick={() => setSelectedRouteIdx(idx)}
                    className={`px-3.5 py-2.5 rounded-xl border text-left text-xs font-medium transition-all cursor-pointer flex items-center justify-between ${
                      selectedRouteIdx === idx
                        ? 'bg-emerald-50 border-emerald-400 text-emerald-900 font-bold'
                        : 'bg-slate-50 border-slate-200 text-slate-700 hover:border-slate-300'
                    }`}
                  >
                    <span>{route.name}</span>
                    <ArrowRight className="w-3.5 h-3.5 text-emerald-600" />
                  </button>
                ))}
              </div>
            </div>

            {/* Starting Battery SoC */}
            <div>
              <div className="flex items-center justify-between text-xs font-mono text-slate-600 mb-1.5">
                <span>STARTING BATTERY SOC</span>
                <span className="text-emerald-700 font-bold">{batteryPercent}%</span>
              </div>
              <input
                type="range"
                min="10"
                max="100"
                value={batteryPercent}
                onChange={(e) => setBatteryPercent(Number(e.target.value))}
                className="w-full accent-emerald-600 h-2 bg-slate-200 rounded-lg cursor-pointer"
              />
            </div>

            {/* AC Intensity & Climate Mode */}
            <div>
              <label className="text-xs font-mono text-slate-500 block mb-2">AIR CONDITIONING / HEAT LOAD</label>
              <div className="grid grid-cols-2 gap-2">
                {['Off', 'Eco (24°C)', 'Medium (22°C)', 'High Chill (18°C)'].map((mode) => (
                  <button
                    key={mode}
                    type="button"
                    onClick={() => setAcMode(mode)}
                    className={`py-2 px-3 rounded-xl border text-xs text-center transition-all cursor-pointer ${
                      acMode === mode
                        ? 'bg-sky-50 border-sky-400 text-sky-700 font-bold'
                        : 'bg-slate-50 border-slate-200 text-slate-600 hover:border-slate-300'
                    }`}
                  >
                    {mode}
                  </button>
                ))}
              </div>
            </div>

            {/* Traffic & Terrain Switches */}
            <div className="grid grid-cols-2 gap-3 pt-2">
              <div>
                <label className="text-[11px] font-mono text-slate-500 block mb-1">TRAFFIC CRAWL</label>
                <select
                  value={trafficLevel}
                  onChange={(e) => setTrafficLevel(e.target.value)}
                  className="w-full bg-slate-50 border border-slate-200 rounded-xl px-2.5 py-1.5 text-xs text-slate-900"
                >
                  <option value="Light">Smooth Highway</option>
                  <option value="Moderate">Moderate Signals</option>
                  <option value="Heavy Bumper-to-Bumper">Heavy Crawl</option>
                </select>
              </div>

              <div>
                <label className="text-[11px] font-mono text-slate-500 block mb-1">TERRAIN PROFILE</label>
                <select
                  value={terrainType}
                  onChange={(e) => setTerrainType(e.target.value)}
                  className="w-full bg-slate-50 border border-slate-200 rounded-xl px-2.5 py-1.5 text-xs text-slate-900"
                >
                  <option value="Plains">Plains</option>
                  <option value="Mixed / Ghats">Mixed / Ghats</option>
                  <option value="Steep Hills">Steep Ghats (Uphill)</option>
                </select>
              </div>
            </div>

            {/* Monsoon Rain Checkbox */}
            <div className="flex items-center justify-between p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs">
              <span className="text-slate-700 font-medium">Monsoon Rain / Waterlogged Roads</span>
              <input
                type="checkbox"
                checked={monsoonRain}
                onChange={(e) => setMonsoonRain(e.target.checked)}
                className="w-4 h-4 accent-sky-600 rounded cursor-pointer"
              />
            </div>
          </div>
        </div>

        {/* Right Column: AI Verdict, Stops & SoC Elevation Graph */}
        <div className="lg:col-span-7 space-y-6">
          {/* AI Verdict Card */}
          {result && (
            <div
              className={`p-6 rounded-3xl border shadow-lg ${
                result.verdictType === 'SAFE'
                  ? 'bg-gradient-to-br from-emerald-50 via-white to-sky-50 border-emerald-200'
                  : result.verdictType === 'CAUTION'
                  ? 'bg-gradient-to-br from-amber-50 via-white to-orange-50 border-amber-200'
                  : 'bg-gradient-to-br from-rose-50 via-white to-red-50 border-rose-200'
              } space-y-4`}
            >
              <div className="flex items-start justify-between">
                <div className="space-y-1">
                  <div className="flex items-center gap-2">
                    <span className="text-xs font-mono font-bold px-2.5 py-0.5 rounded-full bg-slate-900 text-white">
                      AI COPILOT VERDICT
                    </span>
                    <span
                      className={`text-xs font-mono font-bold ${
                        result.verdictType === 'SAFE'
                          ? 'text-emerald-700'
                          : result.verdictType === 'CAUTION'
                          ? 'text-amber-700'
                          : 'text-rose-700'
                      }`}
                    >
                      [{result.verdictType}]
                    </span>
                  </div>
                  <h3 className="text-xl sm:text-2xl font-black font-display text-slate-900">{result.verdict}</h3>
                </div>

                <div className="text-right font-mono">
                  <div className="text-2xl font-black text-slate-900">{result.tripDistanceKm} km</div>
                  <div className="text-xs text-slate-500">~{result.estimatedDurationMinutes} mins</div>
                </div>
              </div>

              <p className="text-sm text-slate-700 leading-relaxed bg-white/80 p-3.5 rounded-2xl border border-slate-200">
                {result.verdictAdvice}
              </p>

              <div className="grid grid-cols-2 sm:grid-cols-3 gap-3 pt-2 text-xs font-mono">
                <div className="p-3 rounded-xl bg-white border border-slate-200">
                  <span className="text-slate-400 block text-[10px]">REAL CONSUMPTION</span>
                  <span className="text-base font-bold text-sky-700">{result.actualAdjustedWhPerKm} Wh/km</span>
                  <span className="text-[10px] text-slate-500 block">(Base: {result.baselineWhPerKm} Wh/km)</span>
                </div>

                <div className="p-3 rounded-xl bg-white border border-slate-200">
                  <span className="text-slate-400 block text-[10px]">EST. ARRIVAL SOC</span>
                  <span className={`text-base font-bold ${result.projectedArrivalSocWithoutCharging > 15 ? 'text-emerald-700' : 'text-rose-600'}`}>
                    {result.projectedArrivalSocWithoutCharging}%
                  </span>
                  <span className="text-[10px] text-slate-500 block">without charging</span>
                </div>

                <div className="p-3 rounded-xl bg-white border border-slate-200 col-span-2 sm:col-span-1">
                  <span className="text-slate-400 block text-[10px]">RECOMMENDED STOPS</span>
                  <span className="text-base font-bold text-slate-900">{result.totalStopsRecommended} Stop</span>
                  <span className="text-[10px] text-emerald-700 block">Optimal highway hub</span>
                </div>
              </div>
            </div>
          )}

          {/* Interactive Route Elevation & Battery SoC Curve Chart */}
          {result && (
            <div className="glass-panel p-5 rounded-3xl space-y-4">
              <RouteElevationChart points={result.batteryProfile} />
            </div>
          )}

          {/* Recommended Charging Stops */}
          {result && result.recommendedStops.length > 0 && (
            <div className="space-y-3">
              <h3 className="text-xs font-mono text-slate-500 uppercase tracking-wider flex items-center gap-2 font-semibold">
                <Zap className="w-4 h-4 text-emerald-600" /> Recommended Charging Stop on Route
              </h3>

              {result.recommendedStops.map((stop, i) => (
                <div
                  key={i}
                  className="glass-card p-5 rounded-2xl space-y-3 relative overflow-hidden"
                >
                  <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                    <div>
                      <div className="flex items-center gap-2">
                        <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-emerald-50 text-emerald-700 border border-emerald-200">
                          KM {stop.distanceFromStartKm}
                        </span>
                        <h4 className="font-bold text-base text-slate-900">{stop.station.name}</h4>
                      </div>
                      <p className="text-xs text-slate-600 mt-1">{stop.whyThisStop}</p>
                    </div>

                    <div className="text-left sm:text-right shrink-0">
                      <div className="text-lg font-black font-display text-emerald-600">{stop.estimatedChargingTimeMinutes} min break</div>
                      <div className="text-xs text-slate-500 font-mono">Charge {stop.kwhToCharge} kWh (₹{stop.costInr})</div>
                    </div>
                  </div>

                  <div className="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-slate-100 text-xs text-slate-600">
                    <div className="flex items-center gap-2 font-mono">
                      <span>Arrive: <strong className="text-amber-600">{stop.arrivalSocPercent}%</strong></span>
                      <span>&rarr;</span>
                      <span>Depart: <strong className="text-emerald-700">{stop.departureSocPercent}%</strong></span>
                    </div>

                    <div className="flex items-center gap-2 flex-wrap">
                      {stop.amenitiesNearby.map((am, idx) => (
                        <span key={idx} className="px-2 py-0.5 rounded-md bg-slate-100 border border-slate-200 text-[10px] text-slate-700">
                          {am}
                        </span>
                      ))}
                      <a
                        href={getGoogleMapsDirUrl(
                          stop.station.location.coordinates[1],
                          stop.station.location.coordinates[0]
                        )}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="px-3 py-1.5 rounded-xl bg-sky-50 hover:bg-sky-500 text-sky-700 hover:text-white border border-sky-200 text-xs font-bold flex items-center gap-1 transition-all"
                      >
                        <Navigation className="w-3 h-3" />
                        <span>Google Maps</span>
                      </a>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>

    </div>
  );
};
