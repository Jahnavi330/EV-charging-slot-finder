import React from 'react';
import {
  Filter,
  Zap,
  SlidersHorizontal,
  MapPin,
  LocateFixed,
  Bike,
  Car,
  Layers,
  ArrowUpDown,
  Star,
  Clock,
  Coffee,
  Activity,
  IndianRupee,
  CheckCircle2
} from 'lucide-react';
import { ConnectorType, StationStatus, SupportedCity, VehicleCategory, SortOption } from '../../types';

interface MapFiltersProps {
  searchQuery: string;
  onSearchChange: (q: string) => void;
  selectedCity: string;
  onCitySelect: (city: SupportedCity) => void;
  cities: SupportedCity[];
  selectedConnectors: ConnectorType[];
  onToggleConnector: (type: ConnectorType) => void;
  selectedOperators: string[];
  onToggleOperator: (op: string) => void;
  minPowerKw: number;
  onMinPowerChange: (kw: number) => void;
  selectedStatuses: StationStatus[];
  onToggleStatus: (status: StationStatus) => void;
  selectedAmenities: string[];
  onToggleAmenity: (amenity: string) => void;
  maxPrice: number;
  onMaxPriceChange: (price: number) => void;
  minRating: number;
  onMinRatingChange: (rating: number) => void;
  open24x7: boolean;
  onToggleOpen24x7: () => void;
  availableOnly: boolean;
  onToggleAvailableOnly: () => void;
  minFreshness: number;
  onMinFreshnessChange: (freshness: number) => void;
  sortBy: SortOption;
  onSortChange: (sort: SortOption) => void;
  onClearFilters: () => void;
  vehicleCategory: VehicleCategory;
  onVehicleCategoryChange: (category: VehicleCategory) => void;
  isNearMeActive: boolean;
  onToggleNearMe: () => void;
  searchRadiusKm: number;
  onSearchRadiusChange: (radius: number) => void;
  totalStationsCount: number;
  userLocation: { lat: number; lng: number } | null;
}

const CONNECTOR_OPTIONS: ConnectorType[] = [
  'CCS2',
  'Type2',
  'Bharat DC-001',
  'GB/T',
  'Ather Grid',
  '15A Socket',
  'CHAdeMO'
];

const OPERATOR_OPTIONS = [
  'Tata Power',
  'Statiq',
  'ChargeZone',
  'Ather Grid',
  'Jio-bp pulse',
  'Zeon Charging',
  'BESCOM',
  'Kazam',
  'Fortum',
  'Shell Recharge',
  'Magenta ChargeGrid',
  'BluSmart'
];

const AMENITY_OPTIONS = [
  '24/7 Washroom',
  'Cafe',
  'EV Lounge',
  'Mall Parking',
  'Security Guard',
  'CCTV',
  'Highway Dhaba',
  'Tyre Inflator',
  'WiFi'
];

const FEATURED_CITIES = [
  'All India',
  'Bengaluru',
  'Delhi NCR',
  'Mumbai',
  'Hyderabad',
  'Pune',
  'Chennai',
  'Kolkata',
  'Ahmedabad',
  'Jaipur'
];

export const MapFilters: React.FC<MapFiltersProps> = ({
  selectedCity,
  onCitySelect,
  cities,
  selectedConnectors,
  onToggleConnector,
  selectedOperators,
  onToggleOperator,
  minPowerKw,
  onMinPowerChange,
  selectedStatuses,
  onToggleStatus,
  selectedAmenities,
  onToggleAmenity,
  maxPrice,
  onMaxPriceChange,
  minRating,
  onMinRatingChange,
  open24x7,
  onToggleOpen24x7,
  availableOnly,
  onToggleAvailableOnly,
  minFreshness,
  onMinFreshnessChange,
  sortBy,
  onSortChange,
  onClearFilters,
  vehicleCategory,
  onVehicleCategoryChange,
  isNearMeActive,
  onToggleNearMe,
  searchRadiusKm,
  onSearchRadiusChange,
  totalStationsCount
}) => {
  const [isOpen, setIsOpen] = React.useState(false);

  const activeFiltersCount =
    selectedConnectors.length +
    selectedOperators.length +
    selectedAmenities.length +
    (minPowerKw > 0 ? 1 : 0) +
    (maxPrice > 0 ? 1 : 0) +
    (minRating > 0 ? 1 : 0) +
    (open24x7 ? 1 : 0) +
    (availableOnly ? 1 : 0) +
    (minFreshness > 0 ? 1 : 0) +
    selectedStatuses.length +
    (vehicleCategory !== 'all' ? 1 : 0);

  const isFastFreePreset = selectedStatuses.includes('FREE') && minPowerKw >= 50;

  const handleToggleFastFreePreset = () => {
    if (isFastFreePreset) {
      if (selectedStatuses.includes('FREE')) onToggleStatus('FREE');
      onMinPowerChange(0);
    } else {
      if (!selectedStatuses.includes('FREE')) onToggleStatus('FREE');
      if (minPowerKw < 50) onMinPowerChange(60);
    }
  };

  // Prioritize the 10 featured cities while keeping any extra cities returned by the backend
  const orderedCities = React.useMemo(() => {
    const rank = new Map(FEATURED_CITIES.map((name, i) => [name, i]));
    return [...cities].sort((a, b) => {
      const ra = rank.has(a.name) ? rank.get(a.name)! : 99;
      const rb = rank.has(b.name) ? rank.get(b.name)! : 99;
      return ra - rb;
    });
  }, [cities]);

  const pillClass = (active: boolean) =>
    `px-3.5 py-1.5 rounded-full text-xs font-semibold shrink-0 border transition-all duration-150 inline-flex items-center gap-1.5 cursor-pointer ${
      active
        ? 'bg-[#059669] border-[#059669] text-white shadow-sm shadow-emerald-600/20'
        : 'bg-white dark:bg-[#151F30] border-[#E2E8F0] dark:border-slate-700/80 text-slate-600 dark:text-slate-300 hover:border-emerald-400 dark:hover:border-emerald-500 hover:text-slate-900 dark:hover:text-white'
    }`;

  return (
    <div className="space-y-3">
      {/* Row 1: City Selection Strip */}
      <div className="flex items-center gap-2 overflow-x-auto pb-1 no-scrollbar">
        <button
          type="button"
          onClick={onToggleNearMe}
          className={`px-3.5 py-1.5 rounded-full shrink-0 text-xs font-semibold border transition-all inline-flex items-center gap-1.5 cursor-pointer ${
            isNearMeActive
              ? 'bg-gradient-to-r from-[#059669] to-[#06B6D4] border-transparent text-white shadow-sm'
              : 'bg-cyan-50 dark:bg-cyan-500/10 border-cyan-200 dark:border-cyan-500/30 text-cyan-700 dark:text-cyan-300 hover:bg-cyan-100 dark:hover:bg-cyan-500/20'
          }`}
        >
          <LocateFixed className="w-3.5 h-3.5" />
          <span>Near Me</span>
        </button>

        {isNearMeActive && (
          <select
            value={searchRadiusKm}
            onChange={(e) => onSearchRadiusChange(Number(e.target.value))}
            className="bg-white dark:bg-[#151F30] border border-cyan-300 dark:border-cyan-500/40 text-cyan-700 dark:text-cyan-300 text-xs font-semibold rounded-full px-3 py-1.5 focus:outline-none cursor-pointer shrink-0"
          >
            <option value={5}>5 km</option>
            <option value={10}>10 km</option>
            <option value={25}>25 km</option>
            <option value={50}>50 km</option>
            <option value={100}>100 km</option>
          </select>
        )}

        <div className="w-px h-5 bg-slate-200 dark:bg-slate-700 shrink-0 mx-0.5" />

        {orderedCities.map((city) => {
          const isSelected = !isNearMeActive && selectedCity === city.name;
          return (
            <button
              key={city.name}
              type="button"
              onClick={() => onCitySelect(city)}
              className={`px-3.5 py-1.5 rounded-full shrink-0 text-xs font-semibold border transition-all inline-flex items-center gap-1.5 cursor-pointer ${
                isSelected
                  ? 'bg-slate-900 dark:bg-emerald-500 border-slate-900 dark:border-emerald-500 text-white shadow-sm'
                  : 'bg-white dark:bg-[#151F30] border-[#E2E8F0] dark:border-slate-700/80 text-slate-600 dark:text-slate-300 hover:border-slate-400 dark:hover:border-slate-500 hover:text-slate-900 dark:hover:text-white'
              }`}
            >
              {isSelected && <MapPin className="w-3 h-3 text-emerald-300 dark:text-white" />}
              <span>{city.name}</span>
              <span
                className={`text-[10px] px-1.5 py-0.2 rounded-full ${
                  isSelected
                    ? 'bg-white/20 text-white'
                    : 'bg-slate-100 dark:bg-slate-800 text-slate-500 dark:text-slate-400'
                }`}
              >
                {city.count}
              </span>
            </button>
          );
        })}
      </div>

      {/* Row 2: Pill Filters + Sort + All Filters */}
      <div className="flex flex-wrap items-center justify-between gap-2.5">
        <div className="flex items-center gap-1.5 overflow-x-auto pb-1 no-scrollbar flex-1 min-w-0">
          <button
            type="button"
            onClick={() => onVehicleCategoryChange('all')}
            className={pillClass(vehicleCategory === 'all')}
          >
            <Layers className="w-3.5 h-3.5" />
            <span>All EVs</span>
          </button>

          <button
            type="button"
            onClick={() => onVehicleCategoryChange('4w')}
            className={pillClass(vehicleCategory === '4w')}
          >
            <Car className="w-3.5 h-3.5" />
            <span>Four Wheelers</span>
          </button>

          <button
            type="button"
            onClick={() => onVehicleCategoryChange('2w')}
            className={pillClass(vehicleCategory === '2w')}
          >
            <Bike className="w-3.5 h-3.5" />
            <span>Two Wheelers</span>
          </button>

          <button type="button" onClick={handleToggleFastFreePreset} className={pillClass(isFastFreePreset)}>
            <Zap className="w-3.5 h-3.5" />
            <span>Free &amp; Fast</span>
          </button>

          <button
            type="button"
            onClick={() => onMaxPriceChange(maxPrice === 15 ? 0 : 15)}
            className={pillClass(maxPrice > 0 && maxPrice <= 15)}
          >
            <IndianRupee className="w-3.5 h-3.5" />
            <span>Budget</span>
          </button>

          <button type="button" onClick={onToggleOpen24x7} className={pillClass(open24x7)}>
            <Clock className="w-3.5 h-3.5" />
            <span>24/7 Open</span>
          </button>

          <button type="button" onClick={onToggleAvailableOnly} className={pillClass(availableOnly)}>
            <CheckCircle2 className="w-3.5 h-3.5" />
            <span>Available Ports</span>
          </button>

          <button
            type="button"
            onClick={() => onMinRatingChange(minRating === 4.5 ? 0 : 4.5)}
            className={pillClass(minRating >= 4.5)}
          >
            <Star className="w-3.5 h-3.5" />
            <span>Top Rated</span>
          </button>

          <button
            type="button"
            onClick={() => onToggleAmenity('Cafe')}
            className={pillClass(selectedAmenities.includes('Cafe'))}
          >
            <Coffee className="w-3.5 h-3.5" />
            <span>Has Cafe</span>
          </button>
        </div>

        {/* Sort + Advanced Filters Toggle */}
        <div className="flex items-center gap-2 shrink-0">
          <div className="inline-flex items-center gap-1.5 bg-white dark:bg-[#151F30] border border-[#E2E8F0] dark:border-slate-700/80 rounded-full px-3 py-1.5 text-xs shadow-sm">
            <ArrowUpDown className="w-3.5 h-3.5 text-[#06B6D4]" />
            <select
              value={sortBy}
              onChange={(e) => onSortChange(e.target.value as SortOption)}
              className="bg-transparent text-slate-700 dark:text-slate-200 font-semibold focus:outline-none cursor-pointer"
              aria-label="Sort charging stations"
            >
              <option value="distance" className="dark:bg-[#151F30]">Nearest</option>
              <option value="power" className="dark:bg-[#151F30]">Fastest (kW)</option>
              <option value="price" className="dark:bg-[#151F30]">Lowest Price</option>
              <option value="rating" className="dark:bg-[#151F30]">Top Rated</option>
              <option value="freshness" className="dark:bg-[#151F30]">Freshest Live</option>
            </select>
          </div>

          <button
            type="button"
            onClick={() => setIsOpen(!isOpen)}
            className={`inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full border text-xs font-semibold transition-all cursor-pointer shadow-sm ${
              activeFiltersCount > 0 || isOpen
                ? 'bg-emerald-50 dark:bg-emerald-500/15 border-emerald-400 dark:border-emerald-500/50 text-[#059669] dark:text-[#10B981]'
                : 'bg-white dark:bg-[#151F30] border-[#E2E8F0] dark:border-slate-700/80 text-slate-700 dark:text-slate-200 hover:border-slate-400'
            }`}
          >
            <SlidersHorizontal className="w-3.5 h-3.5" />
            <span>Filters</span>
            {activeFiltersCount > 0 && (
              <span className="min-w-[18px] h-[18px] px-1 rounded-full bg-[#059669] text-white text-[10px] font-bold flex items-center justify-center">
                {activeFiltersCount}
              </span>
            )}
          </button>
        </div>
      </div>

      {/* Subtle status line */}
      <div className="flex flex-wrap items-center justify-between gap-2 text-xs text-slate-500 dark:text-slate-400 px-0.5">
        <div className="flex items-center gap-2">
          <span className="font-semibold text-slate-900 dark:text-slate-100">
            {totalStationsCount} hub{totalStationsCount === 1 ? '' : 's'}
          </span>
          <span>&bull;</span>
          <span>{isNearMeActive ? `Within ${searchRadiusKm} km of your GPS` : selectedCity}</span>
        </div>
        {activeFiltersCount > 0 && (
          <button
            type="button"
            onClick={onClearFilters}
            className="text-rose-600 dark:text-rose-400 hover:underline font-semibold cursor-pointer"
          >
            Reset {activeFiltersCount} filter{activeFiltersCount > 1 ? 's' : ''}
          </button>
        )}
      </div>

      {/* Expanded Advanced Filter Drawer */}
      {isOpen && (
        <div className="glass-panel p-5 rounded-2xl space-y-5 modal-enter">
          <div className="flex items-center justify-between border-b border-slate-200 dark:border-slate-800 pb-3">
            <span className="font-semibold text-sm text-slate-900 dark:text-slate-50 flex items-center gap-2">
              <Filter className="w-4 h-4 text-[#059669] dark:text-[#10B981]" /> Advanced Filters
            </span>
            {activeFiltersCount > 0 && (
              <button
                type="button"
                onClick={onClearFilters}
                className="text-xs text-rose-600 dark:text-rose-400 hover:underline font-semibold cursor-pointer"
              >
                Reset All ({activeFiltersCount})
              </button>
            )}
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="p-3.5 rounded-xl bg-slate-50 dark:bg-[#0B1220] border border-slate-200 dark:border-slate-800">
              <div className="flex items-center justify-between text-xs text-slate-500 dark:text-slate-400 mb-2">
                <span className="font-semibold uppercase tracking-wide text-[10px]">Min Power</span>
                <span className="text-[#06B6D4] font-bold">
                  {minPowerKw === 0 ? 'Any' : `${minPowerKw} kW+`}
                </span>
              </div>
              <input
                type="range"
                min="0"
                max="120"
                step="30"
                value={minPowerKw}
                onChange={(e) => onMinPowerChange(Number(e.target.value))}
                className="w-full accent-[#06B6D4] h-1.5 bg-slate-200 dark:bg-slate-700 rounded-lg cursor-pointer"
              />
              <div className="flex justify-between text-[10px] text-slate-400 mt-1.5">
                <span>All</span><span>30</span><span>60</span><span>90</span><span>120 kW</span>
              </div>
            </div>

            <div className="p-3.5 rounded-xl bg-slate-50 dark:bg-[#0B1220] border border-slate-200 dark:border-slate-800">
              <div className="flex items-center justify-between text-xs text-slate-500 dark:text-slate-400 mb-2">
                <span className="font-semibold uppercase tracking-wide text-[10px]">Max Tariff</span>
                <span className="text-[#059669] dark:text-[#10B981] font-bold">
                  {maxPrice === 0 ? 'Any' : `≤ ₹${maxPrice}/kWh`}
                </span>
              </div>
              <input
                type="range"
                min="0"
                max="26"
                step="2"
                value={maxPrice}
                onChange={(e) => onMaxPriceChange(Number(e.target.value))}
                className="w-full accent-[#059669] h-1.5 bg-slate-200 dark:bg-slate-700 rounded-lg cursor-pointer"
              />
              <div className="flex justify-between text-[10px] text-slate-400 mt-1.5">
                <span>Any</span><span>₹12</span><span>₹16</span><span>₹20</span><span>₹26</span>
              </div>
            </div>

            <div className="p-3.5 rounded-xl bg-slate-50 dark:bg-[#0B1220] border border-slate-200 dark:border-slate-800 space-y-2.5">
              <div>
                <span className="text-[10px] font-semibold uppercase tracking-wide text-slate-500 dark:text-slate-400 block mb-1.5">
                  Rating
                </span>
                <div className="flex gap-1.5">
                  {[
                    { val: 0, label: 'Any' },
                    { val: 4.0, label: '4.0+' },
                    { val: 4.5, label: '4.5+' }
                  ].map((r) => (
                    <button
                      key={r.val}
                      type="button"
                      onClick={() => onMinRatingChange(r.val)}
                      className={`flex-1 py-1 rounded-lg text-xs font-semibold border cursor-pointer ${
                        minRating === r.val
                          ? 'bg-amber-50 dark:bg-amber-500/15 border-amber-400 text-amber-700 dark:text-amber-300'
                          : 'bg-white dark:bg-[#151F30] border-slate-200 dark:border-slate-700 text-slate-600 dark:text-slate-300'
                      }`}
                    >
                      {r.label}
                    </button>
                  ))}
                </div>
              </div>

              <div>
                <span className="text-[10px] font-semibold uppercase tracking-wide text-slate-500 dark:text-slate-400 flex items-center gap-1 mb-1.5">
                  <Activity className="w-3 h-3 text-[#059669]" /> Freshness
                </span>
                <div className="flex gap-1.5">
                  {[
                    { val: 0, label: 'All' },
                    { val: 50, label: '50%+' },
                    { val: 80, label: '80%+' }
                  ].map((f) => (
                    <button
                      key={f.val}
                      type="button"
                      onClick={() => onMinFreshnessChange(f.val)}
                      className={`flex-1 py-1 rounded-lg text-xs font-semibold border cursor-pointer ${
                        minFreshness === f.val
                          ? 'bg-emerald-50 dark:bg-emerald-500/15 border-emerald-400 text-[#059669] dark:text-[#10B981]'
                          : 'bg-white dark:bg-[#151F30] border-slate-200 dark:border-slate-700 text-slate-600 dark:text-slate-300'
                      }`}
                    >
                      {f.label}
                    </button>
                  ))}
                </div>
              </div>
            </div>
          </div>

          {/* Connectors */}
          <div>
            <label className="text-[11px] font-semibold uppercase tracking-wide text-slate-500 dark:text-slate-400 mb-2 block">
              Connector Standards
            </label>
            <div className="flex flex-wrap gap-1.5">
              {CONNECTOR_OPTIONS.map((type) => (
                <button
                  key={type}
                  type="button"
                  onClick={() => onToggleConnector(type)}
                  className={pillClass(selectedConnectors.includes(type))}
                >
                  {type}
                </button>
              ))}
            </div>
          </div>

          {/* Amenities */}
          <div>
            <label className="text-[11px] font-semibold uppercase tracking-wide text-slate-500 dark:text-slate-400 mb-2 block">
              Amenities
            </label>
            <div className="flex flex-wrap gap-1.5">
              {AMENITY_OPTIONS.map((am) => (
                <button
                  key={am}
                  type="button"
                  onClick={() => onToggleAmenity(am)}
                  className={pillClass(selectedAmenities.includes(am))}
                >
                  {am}
                </button>
              ))}
            </div>
          </div>

          {/* Operators */}
          <div>
            <label className="text-[11px] font-semibold uppercase tracking-wide text-slate-500 dark:text-slate-400 mb-2 block">
              Charging Networks
            </label>
            <div className="flex flex-wrap gap-1.5">
              {OPERATOR_OPTIONS.map((op) => (
                <button
                  key={op}
                  type="button"
                  onClick={() => onToggleOperator(op)}
                  className={pillClass(selectedOperators.includes(op))}
                >
                  {op}
                </button>
              ))}
            </div>
          </div>

          {/* Status */}
          <div>
            <label className="text-[11px] font-semibold uppercase tracking-wide text-slate-500 dark:text-slate-400 mb-2 block">
              Live Status
            </label>
            <div className="flex flex-wrap gap-1.5">
              {[
                { status: 'FREE' as StationStatus, label: 'Available' },
                { status: 'OCCUPIED' as StationStatus, label: 'In Use' },
                { status: 'QUEUE' as StationStatus, label: 'Queue' },
                { status: 'BROKEN' as StationStatus, label: 'Offline' },
                { status: 'ICED' as StationStatus, label: 'ICEd' }
              ].map(({ status, label }) => (
                <button
                  key={status}
                  type="button"
                  onClick={() => onToggleStatus(status)}
                  className={pillClass(selectedStatuses.includes(status))}
                >
                  {label}
                </button>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
