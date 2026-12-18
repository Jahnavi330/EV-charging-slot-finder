import React, { useState, useEffect, useMemo } from 'react';
import {
  IndianRupee,
  Zap,
  TrendingUp,
  Leaf,
  Home,
  Fuel,
  Sparkles,
  Car,
  Gauge,
  BatteryCharging,
  Calendar,
  ArrowUpRight,
  Info
} from 'lucide-react';
import {
  CommutePreset,
  SavingsCalculationRequest,
  SavingsCalculationResponse
} from '../../types';
import { savingsApi } from '../../services/api';

const EV_MODELS: Record<string, { batteryKwh: number; baseWhPerKm: number; category: string }> = {
  'Tata Nexon EV Max': { batteryKwh: 40.5, baseWhPerKm: 142, category: '4W SUV' },
  'Tata Nexon EV (30kWh)': { batteryKwh: 30.2, baseWhPerKm: 144, category: '4W SUV' },
  'Tata Curvv EV (55kWh)': { batteryKwh: 55.0, baseWhPerKm: 134, category: '4W Coupe SUV' },
  'Tata Punch EV (35kWh)': { batteryKwh: 35.0, baseWhPerKm: 130, category: '4W Compact SUV' },
  'Tata Tiago EV (24kWh)': { batteryKwh: 24.0, baseWhPerKm: 130, category: '4W Hatchback' },
  'Mahindra XUV400 (39.4kWh)': { batteryKwh: 39.4, baseWhPerKm: 136, category: '4W SUV' },
  'MG ZS EV (50.3kWh)': { batteryKwh: 50.3, baseWhPerKm: 152, category: '4W SUV' },
  'Hyundai Ioniq 5 (72.6kWh)': { batteryKwh: 72.6, baseWhPerKm: 151, category: '4W Premium Crossover' },
  'BYD Atto 3 (60.48kWh)': { batteryKwh: 60.48, baseWhPerKm: 153, category: '4W SUV' },
  'Ather 450X (3.7kWh)': { batteryKwh: 3.7, baseWhPerKm: 35, category: '2W Scooter' },
  'Ola S1 Pro Gen 2 (4kWh)': { batteryKwh: 4.0, baseWhPerKm: 28.5, category: '2W Scooter' }
};

const FALLBACK_PRESETS: CommutePreset[] = [
  {
    id: 'blr-tech',
    label: 'Bengaluru Tech Commuter',
    subtitle: '45 km/day + weekend Mysuru trips',
    evModel: 'Tata Nexon EV Max',
    dailyCommuteKm: 45,
    weekendTripsKm: 300,
    homeChargingSharePct: 80,
    homeElectricityRateInr: 7.8,
    publicDcRateInr: 18.0,
    acUsagePct: 60,
    compareFuelType: 'Petrol',
    fuelPriceInrPerLitre: 102.9,
    iceMileageKmPerLitre: 13.5
  },
  {
    id: 'mum-ghat',
    label: 'Mumbai Metro + Pune Express',
    subtitle: '60 km/day + highway fast charging',
    evModel: 'Tata Curvv EV (55kWh)',
    dailyCommuteKm: 60,
    weekendTripsKm: 450,
    homeChargingSharePct: 65,
    homeElectricityRateInr: 8.5,
    publicDcRateInr: 19.5,
    acUsagePct: 80,
    compareFuelType: 'Petrol',
    fuelPriceInrPerLitre: 104.2,
    iceMileageKmPerLitre: 12.8
  },
  {
    id: 'del-heavy',
    label: 'Delhi NCR Heavy Driver',
    subtitle: '90 km/day Noida–Gurugram crawl',
    evModel: 'MG ZS EV (50.3kWh)',
    dailyCommuteKm: 90,
    weekendTripsKm: 400,
    homeChargingSharePct: 70,
    homeElectricityRateInr: 7.0,
    publicDcRateInr: 18.5,
    acUsagePct: 85,
    compareFuelType: 'Diesel',
    fuelPriceInrPerLitre: 89.6,
    iceMileageKmPerLitre: 15.5
  },
  {
    id: '2w-urban',
    label: '2W Electric Scooter Rider',
    subtitle: '32 km/day urban errands (Ather)',
    evModel: 'Ather 450X (3.7kWh)',
    dailyCommuteKm: 32,
    weekendTripsKm: 80,
    homeChargingSharePct: 85,
    homeElectricityRateInr: 7.2,
    publicDcRateInr: 15.0,
    acUsagePct: 0,
    compareFuelType: 'Petrol',
    fuelPriceInrPerLitre: 103.0,
    iceMileageKmPerLitre: 42.0
  }
];

function computeClientFallback(req: SavingsCalculationRequest): SavingsCalculationResponse {
  const info = EV_MODELS[req.evModel] || EV_MODELS['Tata Nexon EV Max'];
  const is2w = info.category.includes('2W');
  const acFactor = is2w ? 1 : 1 + (req.acUsagePct / 100) * 0.18;
  const adjustedWhPerKm = Math.round(info.baseWhPerKm * acFactor * 10) / 10;
  const monthlyDistanceKm = Math.round((req.dailyCommuteKm * 26 + req.weekendTripsKm) * 10) / 10;
  const annualDistanceKm = Math.round(monthlyDistanceKm * 12 * 10) / 10;
  const monthlyEnergyKwh = Math.round(((monthlyDistanceKm * adjustedWhPerKm) / 1000) * 1.08 * 10) / 10;
  const homeShare = req.homeChargingSharePct / 100;
  const homeChargingKwh = Math.round(monthlyEnergyKwh * homeShare * 10) / 10;
  const publicFastChargingKwh = Math.round(monthlyEnergyKwh * (1 - homeShare) * 10) / 10;

  const evMonthlyChargingCostInr = Math.round(
    homeChargingKwh * req.homeElectricityRateInr + publicFastChargingKwh * req.publicDcRateInr
  );
  const effectiveBlendedRateInr =
    monthlyEnergyKwh > 0
      ? Math.round((evMonthlyChargingCostInr / monthlyEnergyKwh) * 100) / 100
      : req.homeElectricityRateInr;

  const evMaint = (req.evMonthlyMaintenanceInr ?? 650) * (is2w ? 0.35 : 1);
  const iceMaint = (req.iceMonthlyMaintenanceInr ?? 2800) * (is2w ? 0.35 : 1);
  const evMonthlyTotalCostInr = Math.round(evMonthlyChargingCostInr + evMaint);

  const iceFuelUnits = monthlyDistanceKm / Math.max(1, req.iceMileageKmPerLitre);
  const iceMonthlyFuelCostInr = Math.round(iceFuelUnits * req.fuelPriceInrPerLitre);
  const iceMonthlyTotalCostInr = Math.round(iceMonthlyFuelCostInr + iceMaint);

  const monthlySavingsInr = Math.round(iceMonthlyTotalCostInr - evMonthlyTotalCostInr);
  const annualSavingsInr = monthlySavingsInr * 12;
  const fiveYearSavingsInr = annualSavingsInr * 5;

  const evCostPerKmInr = monthlyDistanceKm > 0 ? Math.round((evMonthlyChargingCostInr / monthlyDistanceKm) * 100) / 100 : 0;
  const iceCostPerKmInr = monthlyDistanceKm > 0 ? Math.round((iceMonthlyFuelCostInr / monthlyDistanceKm) * 100) / 100 : 0;
  const savingsPercentage = iceMonthlyTotalCostInr > 0 ? Math.round((monthlySavingsInr / iceMonthlyTotalCostInr) * 1000) / 10 : 0;

  const co2Factor = req.compareFuelType === 'Diesel' ? 2.68 : req.compareFuelType === 'CNG' ? 2.75 : 2.31;
  const monthlyCo2SavedKg = Math.round(Math.max(0, iceFuelUnits * co2Factor - monthlyEnergyKwh * 0.71) * 10) / 10;
  const treesEquivalentPerYear = Math.round((monthlyCo2SavedKg * 12) / 21);

  const months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  const monthlyBreakdown = months.map((m, idx) => {
    const n = idx + 1;
    const evCumulativeInr = evMonthlyTotalCostInr * n;
    const iceCumulativeInr = iceMonthlyTotalCostInr * n;
    return {
      month: m,
      evCumulativeInr,
      iceCumulativeInr,
      cumulativeSavingsInr: iceCumulativeInr - evCumulativeInr
    };
  });

  const extra20 = Math.round(monthlyEnergyKwh * 0.2 * Math.max(0, req.publicDcRateInr - req.homeElectricityRateInr));
  const tariffTip =
    req.homeChargingSharePct < 70
      ? `Shifting 20% more charging from public DC (₹${req.publicDcRateInr}/kWh) to home AC (₹${req.homeElectricityRateInr}/kWh) saves an extra ₹${extra20.toLocaleString('en-IN')}/month.`
      : `Great tariff mix! Charging ${Math.round(req.homeChargingSharePct)}% at home keeps your blended rate at ₹${effectiveBlendedRateInr}/kWh (₹${evCostPerKmInr}/km vs ₹${iceCostPerKmInr}/km on ${req.compareFuelType}).`;

  return {
    evModel: req.evModel,
    category: info.category,
    batteryKwh: info.batteryKwh,
    monthlyDistanceKm,
    annualDistanceKm,
    baselineWhPerKm: info.baseWhPerKm,
    adjustedConsumptionWhPerKm: adjustedWhPerKm,
    monthlyEnergyKwh,
    homeChargingKwh,
    publicFastChargingKwh,
    effectiveBlendedRateInr,
    evMonthlyChargingCostInr,
    evMonthlyTotalCostInr,
    iceMonthlyFuelCostInr,
    iceMonthlyTotalCostInr,
    monthlySavingsInr,
    annualSavingsInr,
    fiveYearSavingsInr,
    evCostPerKmInr,
    iceCostPerKmInr,
    savingsPercentage,
    monthlyCo2SavedKg,
    treesEquivalentPerYear,
    monthlyBreakdown,
    tariffTip
  };
}

export const SavingsCalculator: React.FC = () => {
  const [presets, setPresets] = useState<CommutePreset[]>(FALLBACK_PRESETS);
  const [activePresetId, setActivePresetId] = useState<string>('blr-tech');

  const [form, setForm] = useState<SavingsCalculationRequest>({
    evModel: 'Tata Nexon EV Max',
    dailyCommuteKm: 45,
    weekendTripsKm: 300,
    homeChargingSharePct: 80,
    homeElectricityRateInr: 7.8,
    publicDcRateInr: 18.0,
    acUsagePct: 60,
    compareFuelType: 'Petrol',
    fuelPriceInrPerLitre: 102.9,
    iceMileageKmPerLitre: 13.5,
    evMonthlyMaintenanceInr: 650,
    iceMonthlyMaintenanceInr: 2800
  });

  const [result, setResult] = useState<SavingsCalculationResponse>(() => computeClientFallback(form));
  const [hoveredMonthIdx, setHoveredMonthIdx] = useState<number | null>(11);

  useEffect(() => {
    savingsApi.getPresets().then((data) => {
      if (data && data.length > 0) setPresets(data);
    });
  }, []);

  useEffect(() => {
    let active = true;
    const localResult = computeClientFallback(form);
    setResult(localResult);

    savingsApi
      .calculate(form)
      .then((res) => {
        if (active && res) setResult(res);
      })
      .catch(() => {
        // Keep instantaneous local calculation
      });

    return () => {
      active = false;
    };
  }, [form]);

  const applyPreset = (preset: CommutePreset) => {
    setActivePresetId(preset.id);
    setForm((prev) => ({
      ...prev,
      evModel: preset.evModel,
      dailyCommuteKm: preset.dailyCommuteKm,
      weekendTripsKm: preset.weekendTripsKm,
      homeChargingSharePct: preset.homeChargingSharePct,
      homeElectricityRateInr: preset.homeElectricityRateInr,
      publicDcRateInr: preset.publicDcRateInr,
      acUsagePct: preset.acUsagePct,
      compareFuelType: preset.compareFuelType,
      fuelPriceInrPerLitre: preset.fuelPriceInrPerLitre,
      iceMileageKmPerLitre: preset.iceMileageKmPerLitre
    }));
  };

  const handleFuelTypeChange = (fuel: 'Petrol' | 'Diesel' | 'CNG') => {
    setActivePresetId('');
    const defaults =
      fuel === 'Petrol'
        ? { price: 102.5, mileage: 14.5 }
        : fuel === 'Diesel'
        ? { price: 89.6, mileage: 16.5 }
        : { price: 76.0, mileage: 20.0 };
    setForm((prev) => ({
      ...prev,
      compareFuelType: fuel,
      fuelPriceInrPerLitre: defaults.price,
      iceMileageKmPerLitre: defaults.mileage
    }));
  };

  const maxChartCost = useMemo(() => {
    return Math.max(
      ...result.monthlyBreakdown.map((m) => Math.max(m.iceCumulativeInr, m.evCumulativeInr)),
      1000
    );
  }, [result.monthlyBreakdown]);

  const activePoint =
    hoveredMonthIdx !== null && result.monthlyBreakdown[hoveredMonthIdx]
      ? result.monthlyBreakdown[hoveredMonthIdx]
      : result.monthlyBreakdown[result.monthlyBreakdown.length - 1];

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8 animate-in fade-in">
      {/* Header */}
      <div className="flex flex-col lg:flex-row lg:items-end justify-between gap-4 border-b border-slate-200 pb-6">
        <div>
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-50 border border-emerald-200 text-emerald-700 text-xs font-mono font-semibold mb-3">
            <IndianRupee className="w-3.5 h-3.5" />
            <span>EV ENERGY CONSUMPTION &amp; SAVINGS STUDIO</span>
          </div>
          <h2 className="text-3xl sm:text-4xl font-black font-display text-slate-900 tracking-tight">
            Consumption &amp;{' '}
            <span className="text-transparent bg-clip-text bg-gradient-to-r from-emerald-600 via-sky-600 to-emerald-500">
              Monthly Savings
            </span>
          </h2>
          <p className="text-sm text-slate-600 mt-1.5 max-w-2xl">
            Model your real monthly kWh electricity consumption across home AC and highway fast chargers, and see exactly how much you save every month vs Petrol, Diesel, or CNG.
          </p>
        </div>

        {/* Quick Preset Chips */}
        <div className="flex flex-wrap gap-2">
          {presets.map((p) => {
            const isActive = activePresetId === p.id;
            return (
              <button
                key={p.id}
                onClick={() => applyPreset(p)}
                className={`px-3 py-2 rounded-xl text-left border transition-all cursor-pointer ${
                  isActive
                    ? 'bg-emerald-50 border-emerald-400 text-slate-900 shadow-sm'
                    : 'bg-white border-slate-200 text-slate-700 hover:border-slate-300'
                }`}
              >
                <div className="text-xs font-bold flex items-center gap-1.5">
                  <Sparkles className={`w-3 h-3 ${isActive ? 'text-emerald-600' : 'text-slate-400'}`} />
                  <span>{p.label}</span>
                </div>
                <div className="text-[10px] text-slate-500 font-mono mt-0.5">{p.subtitle}</div>
              </button>
            );
          })}
        </div>
      </div>

      {/* Main Split Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        {/* Left: Telemetry Inputs */}
        <div className="lg:col-span-5 space-y-5">
          <div className="glass-panel p-6 rounded-3xl border border-slate-200 space-y-5">
            <div className="flex items-center justify-between border-b border-slate-200 pb-3">
              <h3 className="text-sm font-bold text-slate-900 flex items-center gap-2">
                <Car className="w-4 h-4 text-sky-600" />
                <span>Your Driving &amp; Tariff Profile</span>
              </h3>
              <span className="text-[11px] font-mono text-emerald-700 bg-emerald-50 px-2.5 py-0.5 rounded-full border border-emerald-200 font-bold">
                {result.monthlyDistanceKm.toLocaleString('en-IN')} km/mo
              </span>
            </div>

            {/* EV Model */}
            <div>
              <label className="text-[11px] font-mono text-slate-500 block mb-1.5 uppercase">
                Select Indian EV Model
              </label>
              <select
                value={form.evModel}
                onChange={(e) => {
                  setActivePresetId('');
                  setForm({ ...form, evModel: e.target.value });
                }}
                className="w-full bg-slate-50 border border-slate-200 focus:border-emerald-500 rounded-xl px-3.5 py-2.5 text-sm text-slate-900 focus:outline-none cursor-pointer"
              >
                {Object.entries(EV_MODELS).map(([name, info]) => (
                  <option key={name} value={name}>
                    {name} — {info.baseWhPerKm} Wh/km ({info.category})
                  </option>
                ))}
              </select>
            </div>

            {/* Daily Commute + Weekend Trips */}
            <div className="space-y-4">
              <div>
                <div className="flex justify-between text-xs font-mono mb-1">
                  <span className="text-slate-600">DAILY WORKDAY COMMUTE</span>
                  <span className="text-emerald-700 font-bold">{form.dailyCommuteKm} km/day</span>
                </div>
                <input
                  type="range"
                  min={5}
                  max={180}
                  step={5}
                  value={form.dailyCommuteKm}
                  onChange={(e) => {
                    setActivePresetId('');
                    setForm({ ...form, dailyCommuteKm: Number(e.target.value) });
                  }}
                  className="w-full accent-emerald-600 h-2 bg-slate-200 rounded-lg cursor-pointer"
                />
                <div className="flex justify-between text-[10px] text-slate-400 font-mono mt-1">
                  <span>5 km</span>
                  <span>45 km Avg</span>
                  <span>100 km</span>
                  <span>180 km Fleet</span>
                </div>
              </div>

              <div>
                <div className="flex justify-between text-xs font-mono mb-1">
                  <span className="text-slate-600">WEEKEND / HIGHWAY TRIPS</span>
                  <span className="text-sky-700 font-bold">{form.weekendTripsKm} km/month</span>
                </div>
                <input
                  type="range"
                  min={0}
                  max={1500}
                  step={50}
                  value={form.weekendTripsKm}
                  onChange={(e) => {
                    setActivePresetId('');
                    setForm({ ...form, weekendTripsKm: Number(e.target.value) });
                  }}
                  className="w-full accent-sky-600 h-2 bg-slate-200 rounded-lg cursor-pointer"
                />
              </div>
            </div>

            {/* Home vs Public Charging Split */}
            <div className="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-3">
              <div className="flex justify-between text-xs font-mono">
                <span className="text-slate-700 flex items-center gap-1.5 font-semibold">
                  <Home className="w-3.5 h-3.5 text-emerald-600" /> CHARGING MIX
                </span>
                <span className="text-slate-900 font-bold">
                  {form.homeChargingSharePct}% Home / {100 - form.homeChargingSharePct}% Public DC
                </span>
              </div>

              <input
                type="range"
                min={0}
                max={100}
                step={5}
                value={form.homeChargingSharePct}
                onChange={(e) => {
                  setActivePresetId('');
                  setForm({ ...form, homeChargingSharePct: Number(e.target.value) });
                }}
                className="w-full accent-emerald-600 h-2 bg-slate-200 rounded-lg cursor-pointer"
              />

              <div className="grid grid-cols-2 gap-3 pt-1">
                <div>
                  <label className="text-[10px] font-mono text-slate-500 block mb-1">
                    HOME RATE (₹/kWh)
                  </label>
                  <input
                    type="number"
                    min={0}
                    max={25}
                    step={0.5}
                    value={form.homeElectricityRateInr}
                    onChange={(e) =>
                      setForm({ ...form, homeElectricityRateInr: Math.max(0, Number(e.target.value)) })
                    }
                    className="w-full bg-white border border-slate-200 rounded-xl px-3 py-1.5 text-sm font-mono text-emerald-700 font-bold focus:outline-none focus:border-emerald-500"
                  />
                </div>
                <div>
                  <label className="text-[10px] font-mono text-slate-500 block mb-1">
                    PUBLIC DC (₹/kWh)
                  </label>
                  <input
                    type="number"
                    min={5}
                    max={40}
                    step={0.5}
                    value={form.publicDcRateInr}
                    onChange={(e) =>
                      setForm({ ...form, publicDcRateInr: Math.max(0, Number(e.target.value)) })
                    }
                    className="w-full bg-white border border-slate-200 rounded-xl px-3 py-1.5 text-sm font-mono text-sky-700 font-bold focus:outline-none focus:border-sky-500"
                  />
                </div>
              </div>
            </div>

            {/* AC & Summer Load */}
            <div>
              <div className="flex justify-between text-xs font-mono mb-1">
                <span className="text-slate-600">AC &amp; INDIAN HEAT USAGE</span>
                <span className="text-amber-600 font-bold">{form.acUsagePct}%</span>
              </div>
              <input
                type="range"
                min={0}
                max={100}
                step={5}
                value={form.acUsagePct}
                onChange={(e) => {
                  setActivePresetId('');
                  setForm({ ...form, acUsagePct: Number(e.target.value) });
                }}
                className="w-full accent-amber-500 h-2 bg-slate-200 rounded-lg cursor-pointer"
              />
            </div>

            {/* ICE Fuel Comparison */}
            <div className="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-3">
              <div className="flex items-center justify-between">
                <span className="text-[11px] font-mono text-slate-600 flex items-center gap-1.5 font-semibold">
                  <Fuel className="w-3.5 h-3.5 text-rose-500" /> COMPARE AGAINST
                </span>
                <div className="flex gap-1.5">
                  {(['Petrol', 'Diesel', 'CNG'] as const).map((fuel) => (
                    <button
                      key={fuel}
                      type="button"
                      onClick={() => handleFuelTypeChange(fuel)}
                      className={`px-2.5 py-1 rounded-lg text-xs font-bold transition-all cursor-pointer ${
                        form.compareFuelType === fuel
                          ? 'bg-rose-50 text-rose-700 border border-rose-300'
                          : 'bg-white text-slate-600 border border-slate-200 hover:text-slate-900'
                      }`}
                    >
                      {fuel}
                    </button>
                  ))}
                </div>
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="text-[10px] font-mono text-slate-500 block mb-1">
                    {form.compareFuelType.toUpperCase()} PRICE (₹/{form.compareFuelType === 'CNG' ? 'kg' : 'L'})
                  </label>
                  <input
                    type="number"
                    min={40}
                    max={180}
                    step={0.5}
                    value={form.fuelPriceInrPerLitre}
                    onChange={(e) =>
                      setForm({ ...form, fuelPriceInrPerLitre: Math.max(10, Number(e.target.value)) })
                    }
                    className="w-full bg-white border border-slate-200 rounded-xl px-3 py-1.5 text-sm font-mono text-slate-900 focus:outline-none focus:border-rose-400"
                  />
                </div>
                <div>
                  <label className="text-[10px] font-mono text-slate-500 block mb-1">
                    REAL MILEAGE (km/{form.compareFuelType === 'CNG' ? 'kg' : 'L'})
                  </label>
                  <input
                    type="number"
                    min={5}
                    max={60}
                    step={0.5}
                    value={form.iceMileageKmPerLitre}
                    onChange={(e) =>
                      setForm({ ...form, iceMileageKmPerLitre: Math.max(3, Number(e.target.value)) })
                    }
                    className="w-full bg-white border border-slate-200 rounded-xl px-3 py-1.5 text-sm font-mono text-slate-900 focus:outline-none focus:border-rose-400"
                  />
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Right: Consumption & Savings Analytics */}
        <div className="lg:col-span-7 space-y-6">
          {/* Hero Savings Banner */}
          <div className="relative overflow-hidden rounded-3xl border border-emerald-200 bg-gradient-to-br from-emerald-50 via-white to-sky-50 p-6 sm:p-7 shadow-lg shadow-emerald-500/10">
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-6">
              <div>
                <div className="inline-flex items-center gap-1.5 text-xs font-mono text-emerald-700 font-bold uppercase tracking-wider">
                  <TrendingUp className="w-4 h-4" />
                  <span>Estimated Monthly Savings vs {form.compareFuelType}</span>
                </div>
                <div className="text-4xl sm:text-5xl font-black font-display text-slate-900 mt-2 flex items-baseline gap-2">
                  <span className="text-emerald-600">
                    ₹{Math.max(0, result.monthlySavingsInr).toLocaleString('en-IN')}
                  </span>
                  <span className="text-base font-mono text-slate-500 font-normal">/ month</span>
                </div>
                <p className="text-xs text-slate-600 mt-2">
                  You save <strong className="text-slate-900">{result.savingsPercentage}%</strong> on total monthly running + maintenance costs driving{' '}
                  <strong className="text-sky-700">{result.monthlyDistanceKm.toLocaleString('en-IN')} km/mo</strong>.
                </p>
              </div>

              <div className="grid grid-cols-2 sm:grid-cols-1 gap-3 shrink-0">
                <div className="p-3.5 rounded-2xl bg-white border border-slate-200 shadow-sm">
                  <div className="text-[10px] font-mono text-slate-500 uppercase">ANNUAL SAVINGS</div>
                  <div className="text-xl font-black font-display text-slate-900">
                    ₹{Math.max(0, result.annualSavingsInr).toLocaleString('en-IN')}
                  </div>
                </div>
                <div className="p-3.5 rounded-2xl bg-white border border-sky-200 shadow-sm">
                  <div className="text-[10px] font-mono text-sky-700 uppercase font-bold">5-YEAR WEALTH SAVED</div>
                  <div className="text-xl font-black font-display text-sky-600">
                    ₹{(Math.max(0, result.fiveYearSavingsInr) / 100000).toFixed(2)} Lakh
                  </div>
                </div>
              </div>
            </div>
          </div>

          {/* 4 Consumption & Impact Telemetry Cards */}
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-3.5">
            <div className="glass-card p-4 rounded-2xl">
              <div className="flex items-center gap-1.5 text-[10px] font-mono text-slate-500 uppercase">
                <BatteryCharging className="w-3.5 h-3.5 text-emerald-600" />
                <span>Monthly Usage</span>
              </div>
              <div className="text-2xl font-black font-display text-slate-900 mt-1.5">
                {result.monthlyEnergyKwh} <span className="text-xs font-mono text-emerald-600">kWh</span>
              </div>
              <div className="text-[10px] text-slate-500 font-mono mt-1">
                {result.homeChargingKwh} Home &middot; {result.publicFastChargingKwh} DC
              </div>
            </div>

            <div className="glass-card p-4 rounded-2xl">
              <div className="flex items-center gap-1.5 text-[10px] font-mono text-slate-500 uppercase">
                <Gauge className="w-3.5 h-3.5 text-sky-600" />
                <span>Consumption</span>
              </div>
              <div className="text-2xl font-black font-display text-sky-600 mt-1.5">
                {result.adjustedConsumptionWhPerKm} <span className="text-xs font-mono">Wh/km</span>
              </div>
              <div className="text-[10px] text-slate-500 font-mono mt-1">
                ARAI Base: {result.baselineWhPerKm} Wh/km
              </div>
            </div>

            <div className="glass-card p-4 rounded-2xl">
              <div className="flex items-center gap-1.5 text-[10px] font-mono text-slate-500 uppercase">
                <Zap className="w-3.5 h-3.5 text-amber-500" />
                <span>Cost Per KM</span>
              </div>
              <div className="text-2xl font-black font-display text-slate-900 mt-1.5">
                ₹{result.evCostPerKmInr} <span className="text-xs font-mono text-slate-500">/km</span>
              </div>
              <div className="text-[10px] text-rose-600 font-mono mt-1">
                vs ₹{result.iceCostPerKmInr}/km {form.compareFuelType}
              </div>
            </div>

            <div className="glass-card p-4 rounded-2xl">
              <div className="flex items-center gap-1.5 text-[10px] font-mono text-slate-500 uppercase">
                <Leaf className="w-3.5 h-3.5 text-emerald-600" />
                <span>CO₂ Avoided</span>
              </div>
              <div className="text-2xl font-black font-display text-emerald-600 mt-1.5">
                {result.monthlyCo2SavedKg} <span className="text-xs font-mono">kg/mo</span>
              </div>
              <div className="text-[10px] text-slate-500 font-mono mt-1">
                &approx; {result.treesEquivalentPerYear} trees/yr impact
              </div>
            </div>
          </div>

          {/* Monthly Bill Head-to-Head Comparison */}
          <div className="glass-panel p-5 rounded-3xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-xs font-mono text-slate-500 uppercase tracking-wider font-semibold">
                Monthly Total Outflow (Energy + Maintenance)
              </h3>
              <span className="text-[11px] font-mono text-slate-500">
                Blended Rate: <strong className="text-slate-900">₹{result.effectiveBlendedRateInr}/kWh</strong>
              </span>
            </div>

            <div className="space-y-3">
              <div className="space-y-1.5">
                <div className="flex justify-between text-xs font-mono">
                  <span className="text-emerald-700 font-bold flex items-center gap-1.5">
                    <Zap className="w-3.5 h-3.5" /> {result.evModel} (Charging ₹{result.evMonthlyChargingCostInr.toLocaleString('en-IN')} + Maint.)
                  </span>
                  <span className="text-slate-900 font-bold">₹{result.evMonthlyTotalCostInr.toLocaleString('en-IN')} / mo</span>
                </div>
                <div className="w-full h-3.5 rounded-full bg-slate-100 overflow-hidden">
                  <div
                    className="h-full rounded-full bg-gradient-to-r from-emerald-500 to-sky-500 transition-all duration-500"
                    style={{
                      width: `${Math.min(100, Math.max(8, (result.evMonthlyTotalCostInr / Math.max(1, result.iceMonthlyTotalCostInr)) * 100))}%`
                    }}
                  />
                </div>
              </div>

              <div className="space-y-1.5">
                <div className="flex justify-between text-xs font-mono">
                  <span className="text-rose-600 font-bold flex items-center gap-1.5">
                    <Fuel className="w-3.5 h-3.5" /> {form.compareFuelType} Vehicle (Fuel ₹{result.iceMonthlyFuelCostInr.toLocaleString('en-IN')} + Maint.)
                  </span>
                  <span className="text-rose-700 font-bold">₹{result.iceMonthlyTotalCostInr.toLocaleString('en-IN')} / mo</span>
                </div>
                <div className="w-full h-3.5 rounded-full bg-slate-100 overflow-hidden">
                  <div className="h-full rounded-full bg-gradient-to-r from-amber-400 to-rose-500 w-full transition-all duration-500" />
                </div>
              </div>
            </div>
          </div>

          {/* 12-Month Cumulative Savings Trajectory */}
          <div className="glass-panel p-5 rounded-3xl space-y-4">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div>
                <h3 className="text-xs font-mono text-slate-600 uppercase tracking-wider flex items-center gap-1.5 font-semibold">
                  <Calendar className="w-3.5 h-3.5 text-sky-600" />
                  <span>12-Month Cumulative Spend vs Savings</span>
                </h3>
                <p className="text-[11px] text-slate-500 mt-0.5">
                  Hover any month bar to inspect cumulative EV vs {form.compareFuelType} cost
                </p>
              </div>

              {activePoint && (
                <div className="px-3 py-1.5 rounded-xl bg-slate-50 border border-slate-200 text-xs font-mono flex flex-wrap items-center gap-3">
                  <span className="text-slate-900 font-bold">{activePoint.month}</span>
                  <span className="text-emerald-700 font-semibold">EV: ₹{activePoint.evCumulativeInr.toLocaleString('en-IN')}</span>
                  <span className="text-rose-600 font-semibold">{form.compareFuelType}: ₹{activePoint.iceCumulativeInr.toLocaleString('en-IN')}</span>
                  <span className="text-sky-700 font-bold flex items-center gap-0.5">
                    <ArrowUpRight className="w-3.5 h-3.5" />
                    Saved ₹{activePoint.cumulativeSavingsInr.toLocaleString('en-IN')}
                  </span>
                </div>
              )}
            </div>

            <div className="grid grid-cols-12 gap-1.5 sm:gap-2 items-end h-44 pt-4">
              {result.monthlyBreakdown.map((pt, idx) => {
                const iceH = Math.max(10, Math.round((pt.iceCumulativeInr / maxChartCost) * 100));
                const evH = Math.max(6, Math.round((pt.evCumulativeInr / maxChartCost) * 100));
                const isHovered = hoveredMonthIdx === idx;
                return (
                  <div
                    key={pt.month}
                    onMouseEnter={() => setHoveredMonthIdx(idx)}
                    className={`flex flex-col items-center justify-end h-full gap-1.5 cursor-pointer rounded-lg p-1 transition-colors ${
                      isHovered ? 'bg-slate-100' : ''
                    }`}
                  >
                    <div className="w-full flex items-end justify-center gap-0.5 sm:gap-1 h-32">
                      <div
                        className="w-1/2 rounded-t-md bg-gradient-to-t from-rose-400 to-rose-500 transition-all duration-300"
                        style={{ height: `${iceH}%` }}
                        title={`${pt.month} ${form.compareFuelType}: ₹${pt.iceCumulativeInr.toLocaleString('en-IN')}`}
                      />
                      <div
                        className="w-1/2 rounded-t-md bg-gradient-to-t from-emerald-500 to-sky-500 transition-all duration-300"
                        style={{ height: `${evH}%` }}
                        title={`${pt.month} EV: ₹${pt.evCumulativeInr.toLocaleString('en-IN')}`}
                      />
                    </div>
                    <span className={`text-[10px] font-mono ${isHovered ? 'text-emerald-700 font-bold' : 'text-slate-500'}`}>
                      {pt.month}
                    </span>
                  </div>
                );
              })}
            </div>

            <div className="flex items-center justify-between text-[11px] font-mono text-slate-500 pt-2 border-t border-slate-200">
              <div className="flex items-center gap-4">
                <span className="flex items-center gap-1.5">
                  <span className="w-2.5 h-2.5 rounded-sm bg-emerald-500" /> EV Cumulative Cost
                </span>
                <span className="flex items-center gap-1.5">
                  <span className="w-2.5 h-2.5 rounded-sm bg-rose-500" /> {form.compareFuelType} Cumulative Cost
                </span>
              </div>
              <span className="text-emerald-700 font-bold">
                12-Mo Net Gain: ₹{Math.max(0, result.annualSavingsInr).toLocaleString('en-IN')}
              </span>
            </div>
          </div>

          {/* Tariff Optimization Tip */}
          <div className="p-4 rounded-2xl bg-sky-50 border border-sky-200 flex items-start gap-3 text-xs text-slate-700">
            <Info className="w-4 h-4 text-sky-600 shrink-0 mt-0.5" />
            <div>
              <div className="font-mono text-sky-700 font-bold text-[11px] uppercase mb-0.5">
                Tariff Optimization Insight
              </div>
              <p className="leading-relaxed">{result.tariffTip}</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
