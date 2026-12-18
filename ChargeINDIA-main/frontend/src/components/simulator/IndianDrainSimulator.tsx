import React, { useState, useEffect } from 'react';
import { Flame, Gauge, AlertOctagon, Droplets, Mountain, Info } from 'lucide-react';
import { DrainSimulationResponse } from '../../types';
import { simulatorApi } from '../../services/api';

export const IndianDrainSimulator: React.FC = () => {
  const [selectedEv, setSelectedEv] = useState('Tata Nexon EV Max');
  const [ambientTemp, setAmbientTemp] = useState(42);
  const [acIntensity, setAcIntensity] = useState('Medium 22°C');
  const [trafficLevel, setTrafficLevel] = useState('Heavy Crawl');
  const [potholeRoughness, setPotholeRoughness] = useState(3);
  const [elevationMeters, setElevationMeters] = useState(600);
  const [monsoonDrag, setMonsoonDrag] = useState(false);
  const [cruisingSpeed, setCruisingSpeed] = useState(90);
  const [monthlyDistanceKm, setMonthlyDistanceKm] = useState(1200);

  const [simulation, setSimulation] = useState<DrainSimulationResponse | null>(null);

  const runSimulation = async () => {
    try {
      const res = await simulatorApi.simulateDrain({
        evModel: selectedEv,
        batteryKwh: 40.5,
        claimedRangeKm: 437,
        ambientTempCelsius: ambientTemp,
        acCoolingIntensity: acIntensity,
        trafficCongestion: trafficLevel,
        monsoonWaterDrag: monsoonDrag,
        potholeRoadRoughness: potholeRoughness,
        elevationGainMeters: elevationMeters,
        averageCruisingSpeedKmh: cruisingSpeed,
        monthlyDistanceKm
      });
      setSimulation(res);
    } catch (err) {
      console.error(err);
    }
  };

  useEffect(() => {
    runSimulation();
  }, [selectedEv, ambientTemp, acIntensity, trafficLevel, potholeRoughness, elevationMeters, monsoonDrag, cruisingSpeed, monthlyDistanceKm]);

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8 animate-in fade-in">
      {/* Header */}
      <div className="border-b border-slate-200 pb-6">
        <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-sky-50 border border-sky-200 text-sky-700 text-xs font-mono font-semibold mb-2">
          <Gauge className="w-3.5 h-3.5" />
          <span>INDIAN ROAD ENVIRONMENT MODEL</span>
        </div>
        <h2 className="text-3xl sm:text-4xl font-black font-display text-slate-900">
          Indian Road{' '}
          <span className="text-transparent bg-clip-text bg-gradient-to-r from-sky-600 via-emerald-600 to-sky-600">
            Battery Drain Simulator
          </span>
        </h2>
        <p className="text-sm text-slate-600 mt-1 max-w-3xl">
          ARAI testing is conducted in 25°C labs with AC switched off. Real Indian driving faces 44°C blistering sun, bumper-to-bumper traffic idle draw, Western Ghats climbs, and monsoon water resistance.
        </p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        {/* Left: Interactive Controls */}
        <div className="lg:col-span-6 space-y-6">
          <div className="glass-panel p-6 rounded-3xl space-y-5">
            {/* EV Model */}
            <div>
              <label className="text-xs font-mono text-slate-500 block mb-2">VEHICLE PROFILE</label>
              <select
                value={selectedEv}
                onChange={(e) => setSelectedEv(e.target.value)}
                className="w-full bg-slate-50 border border-slate-200 rounded-xl px-3.5 py-2.5 text-sm text-slate-900 focus:outline-none focus:border-emerald-500"
              >
                <option value="Tata Nexon EV Max">Tata Nexon EV Max (Claimed: 437 km)</option>
                <option value="Tata Curvv EV (55kWh)">Tata Curvv EV (Claimed: 585 km)</option>
                <option value="Tata Punch EV (35kWh)">Tata Punch EV (Claimed: 421 km)</option>
                <option value="Mahindra XUV400 (39.4kWh)">Mahindra XUV400 (Claimed: 456 km)</option>
                <option value="MG ZS EV (50.3kWh)">MG ZS EV (Claimed: 461 km)</option>
                <option value="Hyundai Ioniq 5 (72.6kWh)">Hyundai Ioniq 5 (Claimed: 631 km)</option>
              </select>
            </div>

            {/* Ambient Summer Heat Slider */}
            <div>
              <div className="flex items-center justify-between text-xs font-mono text-slate-600 mb-1.5">
                <span className="flex items-center gap-1.5 text-amber-600 font-semibold">
                  <Flame className="w-3.5 h-3.5" /> AMBIENT SUMMER HEAT
                </span>
                <span className="font-bold text-slate-900">{ambientTemp}°C</span>
              </div>
              <input
                type="range"
                min="20"
                max="48"
                value={ambientTemp}
                onChange={(e) => setAmbientTemp(Number(e.target.value))}
                className="w-full accent-amber-500 h-2 bg-slate-200 rounded-lg cursor-pointer"
              />
              <div className="flex justify-between text-[10px] text-slate-400 font-mono mt-1">
                <span>20°C Mild</span>
                <span>32°C Summer</span>
                <span>42°C Delhi/Hyd Peak</span>
                <span>48°C Heatwave</span>
              </div>
            </div>

            {/* AC Intensity */}
            <div>
              <label className="text-xs font-mono text-slate-500 block mb-2">AIR CONDITIONING CABIN CHILL</label>
              <div className="grid grid-cols-4 gap-2">
                {['Off', 'Eco 24°C', 'Medium 22°C', 'Chilled 18°C'].map((ac) => (
                  <button
                    key={ac}
                    type="button"
                    onClick={() => setAcIntensity(ac)}
                    className={`py-2 px-2 rounded-xl text-xs text-center border transition-all cursor-pointer ${
                      acIntensity === ac
                        ? 'bg-sky-50 border-sky-400 text-sky-700 font-bold'
                        : 'bg-slate-50 border-slate-200 text-slate-600'
                    }`}
                  >
                    {ac}
                  </button>
                ))}
              </div>
            </div>

            {/* Traffic Congestion */}
            <div>
              <label className="text-xs font-mono text-slate-500 block mb-2">TRAFFIC BOTTLENECKS</label>
              <div className="grid grid-cols-3 gap-2">
                {[
                  { id: 'Highway Smooth', label: 'Expressway' },
                  { id: 'Moderate City', label: 'City Signals' },
                  { id: 'Heavy Crawl', label: 'Silk Board Crawl' }
                ].map((t) => (
                  <button
                    key={t.id}
                    type="button"
                    onClick={() => setTrafficLevel(t.id)}
                    className={`py-2 px-2 rounded-xl text-xs text-center border transition-all cursor-pointer ${
                      trafficLevel === t.id
                        ? 'bg-emerald-50 border-emerald-400 text-emerald-700 font-bold'
                        : 'bg-slate-50 border-slate-200 text-slate-600'
                    }`}
                  >
                    {t.label}
                  </button>
                ))}
              </div>
            </div>

            {/* Ghats Elevation Gain */}
            <div>
              <div className="flex items-center justify-between text-xs font-mono text-slate-600 mb-1.5">
                <span className="flex items-center gap-1.5 text-sky-700 font-semibold">
                  <Mountain className="w-3.5 h-3.5" /> GHAT CLIMB ELEVATION
                </span>
                <span className="font-bold text-slate-900">{elevationMeters} meters</span>
              </div>
              <input
                type="range"
                min="0"
                max="1200"
                step="100"
                value={elevationMeters}
                onChange={(e) => setElevationMeters(Number(e.target.value))}
                className="w-full accent-sky-600 h-2 bg-slate-200 rounded-lg cursor-pointer"
              />
              <div className="flex justify-between text-[10px] text-slate-400 font-mono mt-1">
                <span>0m Plains</span>
                <span>400m Lonavala</span>
                <span>800m Western Ghats</span>
                <span>1200m Ooty/Munnar</span>
              </div>
            </div>

            {/* Highway Cruising Speed & Monthly Usage */}
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div>
                <div className="flex items-center justify-between text-xs font-mono text-slate-600 mb-1">
                  <span>CRUISING SPEED</span>
                  <span className="font-bold text-slate-900">{cruisingSpeed} km/h</span>
                </div>
                <input
                  type="range"
                  min="50"
                  max="130"
                  step="5"
                  value={cruisingSpeed}
                  onChange={(e) => setCruisingSpeed(Number(e.target.value))}
                  className="w-full accent-emerald-600 h-2 bg-slate-200 rounded-lg cursor-pointer"
                />
              </div>

              <div>
                <div className="flex items-center justify-between text-xs font-mono text-slate-600 mb-1">
                  <span>MONTHLY DISTANCE</span>
                  <span className="font-bold text-sky-700">{monthlyDistanceKm} km</span>
                </div>
                <input
                  type="range"
                  min="300"
                  max="3000"
                  step="100"
                  value={monthlyDistanceKm}
                  onChange={(e) => setMonthlyDistanceKm(Number(e.target.value))}
                  className="w-full accent-sky-600 h-2 bg-slate-200 rounded-lg cursor-pointer"
                />
              </div>
            </div>

            {/* Pothole Roughness & Monsoon Water Resistance */}
            <div className="grid grid-cols-2 gap-4 pt-2">
              <div>
                <label className="text-xs font-mono text-slate-500 block mb-1">ROAD CRATER INDEX (1-5)</label>
                <input
                  type="range"
                  min="1"
                  max="5"
                  value={potholeRoughness}
                  onChange={(e) => setPotholeRoughness(Number(e.target.value))}
                  className="w-full accent-rose-500 h-2 bg-slate-200 rounded-lg cursor-pointer"
                />
                <span className="text-[10px] text-slate-500 font-mono">Level {potholeRoughness} / 5</span>
              </div>

              <div className="flex flex-col justify-end">
                <label className="flex items-center gap-2 p-2.5 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-700 cursor-pointer font-medium">
                  <Droplets className="w-4 h-4 text-sky-600" />
                  <span>Monsoon Drag</span>
                  <input
                    type="checkbox"
                    checked={monsoonDrag}
                    onChange={(e) => setMonsoonDrag(e.target.checked)}
                    className="ml-auto w-4 h-4 accent-sky-600"
                  />
                </label>
              </div>
            </div>
          </div>
        </div>

        {/* Right: Simulation Output & Comparison */}
        <div className="lg:col-span-6 space-y-6">
          {simulation && (
            <div className="glass-panel p-6 rounded-3xl space-y-6">
              {/* Claimed vs Real Range Gauge Cards */}
              <div className="grid grid-cols-2 gap-4">
                <div className="p-4 rounded-2xl bg-slate-50 border border-slate-200 text-center">
                  <span className="text-[11px] font-mono text-slate-500 block">ARAI CLAIMED RANGE</span>
                  <div className="text-3xl font-black font-display text-slate-500 mt-1">
                    {simulation.claimedRangeKm} <span className="text-sm">km</span>
                  </div>
                  <span className="text-[10px] text-slate-400 font-mono">25°C Lab Test (AC Off)</span>
                </div>

                <div className="p-4 rounded-2xl bg-gradient-to-br from-emerald-50 via-white to-sky-50 border border-emerald-300 text-center shadow-sm">
                  <span className="text-[11px] font-mono text-emerald-700 block font-bold">REAL-WORLD INDIAN RANGE</span>
                  <div className="text-3xl font-black font-display text-slate-900 mt-1">
                    {simulation.estimatedRealRangeKm} <span className="text-sm">km</span>
                  </div>
                  <span className="text-[10px] text-rose-600 font-mono font-semibold">
                    -{simulation.rangeLossPercentage}% Range Penalty
                  </span>
                </div>
              </div>

              {/* Loss Factor Breakdown */}
              <div className="space-y-3">
                <h3 className="text-xs font-mono text-slate-500 uppercase tracking-wider flex items-center gap-1.5 font-semibold">
                  <AlertOctagon className="w-3.5 h-3.5 text-amber-500" /> Percentage Energy Loss Breakdown
                </h3>

                <div className="space-y-2.5">
                  {Object.entries(simulation.breakdownLosses).map(([factor, lossPct], idx) => (
                    <div key={idx} className="space-y-1">
                      <div className="flex justify-between text-xs font-mono">
                        <span className="text-slate-700">{factor}</span>
                        <span className="text-rose-600 font-bold">-{lossPct}%</span>
                      </div>
                      <div className="w-full bg-slate-100 h-2 rounded-full overflow-hidden">
                        <div
                          className="h-full bg-gradient-to-r from-amber-400 to-rose-500"
                          style={{ width: `${Math.min(100, lossPct * 3.5)}%` }}
                        />
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Wh/km Consumption, Cost & Monthly Savings */}
              <div className="grid grid-cols-2 gap-3 p-4 rounded-2xl bg-slate-50 border border-slate-200 text-xs font-mono">
                <div>
                  <span className="text-slate-500 block">REAL ENERGY CONSUMPTION</span>
                  <span className="text-lg font-bold text-sky-700">{simulation.adjustedWhKm} Wh/km</span>
                  <span className="text-[10px] text-slate-500 block">(Base: {simulation.baselineWhKm} Wh/km)</span>
                </div>
                <div>
                  <span className="text-slate-500 block">FAST DC RUNNING COST</span>
                  <span className="text-lg font-bold text-emerald-700">₹{simulation.costPerKmInr} / km</span>
                  <span className="text-[10px] text-slate-500 block">@ ₹18.5/kWh fast tariff</span>
                </div>
                {simulation.monthlyEnergyKwh !== undefined && (
                  <div>
                    <span className="text-slate-500 block">MONTHLY CONSUMPTION</span>
                    <span className="text-lg font-bold text-slate-900">{simulation.monthlyEnergyKwh} kWh</span>
                    <span className="text-[10px] text-slate-500 block">For {monthlyDistanceKm} km/mo</span>
                  </div>
                )}
                {simulation.estimatedMonthlySavingsVsPetrolInr !== undefined && (
                  <div>
                    <span className="text-slate-500 block">EST. MONTHLY SAVINGS</span>
                    <span className="text-lg font-bold text-emerald-700">₹{simulation.estimatedMonthlySavingsVsPetrolInr.toLocaleString('en-IN')}/mo</span>
                    <span className="text-[10px] text-slate-500 block">vs Petrol (blended mix)</span>
                  </div>
                )}
              </div>

              {/* Engineering Insights */}
              <div className="space-y-2 pt-2 border-t border-slate-200">
                <div className="text-xs font-mono text-slate-500 flex items-center gap-1.5 font-semibold">
                  <Info className="w-3.5 h-3.5 text-emerald-600" />
                  <span>CHARGEINDIA FIELD INSIGHTS</span>
                </div>
                {simulation.comparisonInsights.map((insight, i) => (
                  <p key={i} className="text-xs text-slate-700 leading-relaxed bg-slate-50 p-2.5 rounded-xl border border-slate-200">
                    &bull; {insight}
                  </p>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
