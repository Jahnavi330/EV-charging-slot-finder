import React, { useState, useEffect, useMemo } from 'react';
import { Navbar, ActiveTab } from './components/layout/Navbar';
import { MobileBottomNav } from './components/layout/MobileBottomNav';
import { Footer } from './components/layout/Footer';
import { HeroSection } from './components/hero/HeroSection';
import { EVMap } from './components/map/EVMap';
import { MapFilters } from './components/map/MapFilters';
import { StationCard, StationCardSkeleton } from './components/map/StationCard';
import { StationDrawer } from './components/map/StationDrawer';
import { AddStationModal } from './components/map/AddStationModal';
import { BookSlotModal } from './components/bookings/BookSlotModal';
import { BookingsView } from './components/bookings/BookingsView';
import { CheckinModal } from './components/checkin/CheckinModal';
import { LiveStatusTicker } from './components/checkin/LiveStatusTicker';
import { RangeCopilot } from './components/copilot/RangeCopilot';
import { IndianDrainSimulator } from './components/simulator/IndianDrainSimulator';
import { SavingsCalculator } from './components/savings/SavingsCalculator';
import { CommunityFeed } from './components/community/CommunityFeed';
import { VoiceSearchModal } from './components/voice/VoiceSearchModal';
import { ARStationFinder } from './components/ar/ARStationFinder';
import { PhoneAuthModal } from './components/auth/PhoneAuthModal';
import { LayoutGrid, Map as MapIcon, Columns2, History, AlertCircle, RefreshCw, Search } from 'lucide-react';

import {
  Station,
  SupportedCity,
  ConnectorType,
  StationStatus,
  VehicleCategory,
  SortOption,
  SlotBooking,
  Checkin
} from './types';
import { stationApi, bookingsApi } from './services/api';
import { useLiveSocket } from './context/LiveSocketContext';
import { useAuth } from './context/AuthContext';
import { useToast } from './context/ToastContext';

const RECENT_KEY = 'chargeindia_recently_viewed';

export function App() {
  const [activeTab, setActiveTab] = useState<ActiveTab>('map');
  const { user } = useAuth();
  const { stationUpdates } = useLiveSocket();
  const { showToast } = useToast();

  // Stations State
  const [stations, setStations] = useState<Station[]>([]);
  const [loadingStations, setLoadingStations] = useState(true);
  const [stationsError, setStationsError] = useState(false);
  const [selectedStation, setSelectedStation] = useState<Station | null>(null);
  const [drawerStation, setDrawerStation] = useState<Station | null>(null);
  const [recentCheckins, setRecentCheckins] = useState<Checkin[]>([]);
  const [recentlyViewedIds, setRecentlyViewedIds] = useState<string[]>(() => {
    try {
      const saved = localStorage.getItem(RECENT_KEY);
      return saved ? JSON.parse(saved) : [];
    } catch {
      return [];
    }
  });

  // Cities State
  const [cities, setCities] = useState<SupportedCity[]>([]);
  const [selectedCity, setSelectedCity] = useState<SupportedCity>({
    name: 'Bengaluru',
    count: 45,
    lat: 12.9716,
    lng: 77.5946
  });

  // Filter States
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedConnectors, setSelectedConnectors] = useState<ConnectorType[]>([]);
  const [selectedOperators, setSelectedOperators] = useState<string[]>([]);
  const [minPowerKw, setMinPowerKw] = useState(0);
  const [selectedStatuses, setSelectedStatuses] = useState<StationStatus[]>([]);
  const [selectedAmenities, setSelectedAmenities] = useState<string[]>([]);
  const [maxPrice, setMaxPrice] = useState(0);
  const [minRating, setMinRating] = useState(0);
  const [open24x7, setOpen24x7] = useState(false);
  const [availableOnly, setAvailableOnly] = useState(false);
  const [minFreshness, setMinFreshness] = useState(0);
  const [sortBy, setSortBy] = useState<SortOption>('distance');
  const [vehicleCategory, setVehicleCategory] = useState<VehicleCategory>('all');
  const [viewMode, setViewMode] = useState<'split' | 'map' | 'list'>('split');

  // User Geolocation & Near Me Mode
  const [userLocation, setUserLocation] = useState<{ lat: number; lng: number } | null>(null);
  const [isNearMeActive, setIsNearMeActive] = useState(false);
  const [searchRadiusKm, setSearchRadiusKm] = useState(25);

  // Modals
  const [isAuthOpen, setIsAuthOpen] = useState(false);
  const [isAddStationOpen, setIsAddStationOpen] = useState(false);
  const [isVoiceOpen, setIsVoiceOpen] = useState(false);
  const [isAROpen, setIsAROpen] = useState(false);
  const [checkinStation, setCheckinStation] = useState<Station | null>(null);
  const [bookingStation, setBookingStation] = useState<Station | null>(null);
  const [myBookings, setMyBookings] = useState<SlotBooking[]>([]);

  const trackViewed = (st: Station) => {
    setRecentlyViewedIds((prev) => {
      const next = [st.id, ...prev.filter((id) => id !== st.id)].slice(0, 6);
      try {
        localStorage.setItem(RECENT_KEY, JSON.stringify(next));
      } catch {
        // ignore storage quota
      }
      return next;
    });
  };

  const handleOpenDetails = (st: Station) => {
    setSelectedStation(st);
    setDrawerStation(st);
    trackViewed(st);
  };

  const handleSelectStation = (st: Station) => {
    setSelectedStation(st);
    trackViewed(st);
  };

  const loadMyBookings = () => {
    bookingsApi.getMyBookings().then((data) => {
      if (data) setMyBookings(data);
    });
  };

  const scrollToMap = () => {
    if (activeTab !== 'map') {
      setActiveTab('map');
      window.setTimeout(() => {
        document.getElementById('stations-map-view')?.scrollIntoView({ behavior: 'smooth' });
      }, 80);
    } else {
      document.getElementById('stations-map-view')?.scrollIntoView({ behavior: 'smooth' });
    }
  };

  // Load Cities, Bookings & Auto-detect Location
  useEffect(() => {
    loadMyBookings();
    stationApi.getCities().then((data) => {
      if (data && data.length > 0) {
        setCities(data);
        const current = data.find((c) => c.name === selectedCity.name);
        if (current) setSelectedCity(current);
      }
    });

    if (navigator.geolocation) {
      navigator.geolocation.getCurrentPosition(
        (pos) => {
          setUserLocation({ lat: pos.coords.latitude, lng: pos.coords.longitude });
        },
        (err) => console.log('Location access skipped:', err.message)
      );
    }
  }, []);

  const handleToggleNearMe = () => {
    if (!isNearMeActive) {
      if (!userLocation && navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(
          (pos) => {
            const loc = { lat: pos.coords.latitude, lng: pos.coords.longitude };
            setUserLocation(loc);
            setIsNearMeActive(true);
            showToast({ type: 'success', title: 'GPS location active', message: `Showing chargers within ${searchRadiusKm} km.` });
          },
          (err) => showToast({ type: 'error', title: 'GPS unavailable', message: err.message })
        );
      } else {
        setIsNearMeActive(true);
      }
    } else {
      setIsNearMeActive(false);
    }
  };

  const handleCitySelect = (city: SupportedCity) => {
    setIsNearMeActive(false);
    setSelectedCity(city);
  };

  const fetchStations = async () => {
    setLoadingStations(true);
    setStationsError(false);
    try {
      const isNear = isNearMeActive && userLocation;
      const data = await stationApi.getStations({
        lat: isNear ? userLocation.lat : undefined,
        lng: isNear ? userLocation.lng : undefined,
        radiusKm: isNear ? searchRadiusKm : undefined,
        city: isNear ? undefined : selectedCity.name === 'All India' ? undefined : selectedCity.name,
        search: searchQuery || undefined,
        vehicleType: vehicleCategory !== 'all' ? (vehicleCategory === '4w' ? '4W' : '2W') : undefined,
        connectorTypes: selectedConnectors.length > 0 ? selectedConnectors : undefined,
        operators: selectedOperators.length > 0 ? selectedOperators : undefined,
        minPowerKw: minPowerKw > 0 ? minPowerKw : undefined,
        status: selectedStatuses.length > 0 ? selectedStatuses : undefined,
        amenities: selectedAmenities.length > 0 ? selectedAmenities : undefined,
        maxPrice: maxPrice > 0 ? maxPrice : undefined,
        minRating: minRating > 0 ? minRating : undefined,
        open24x7: open24x7 || undefined,
        availableOnly: availableOnly || undefined,
        minFreshness: minFreshness > 0 ? minFreshness : undefined,
        sortBy,
        evModel: user?.evModel
      });
      setStations(data || []);
    } catch (err) {
      console.error(err);
      setStations([]);
      setStationsError(true);
    } finally {
      setLoadingStations(false);
    }
  };

  useEffect(() => {
    fetchStations();
  }, [
    selectedCity,
    searchQuery,
    selectedConnectors,
    selectedOperators,
    minPowerKw,
    selectedStatuses,
    selectedAmenities,
    maxPrice,
    minRating,
    open24x7,
    availableOnly,
    minFreshness,
    sortBy,
    vehicleCategory,
    isNearMeActive,
    searchRadiusKm,
    userLocation
  ]);

  // Apply Live WebSocket updates
  useEffect(() => {
    if (Object.keys(stationUpdates).length > 0) {
      setStations((prev) =>
        prev.map((st) => (stationUpdates[st.id] ? { ...st, status: stationUpdates[st.id] } : st))
      );
      setSelectedStation((prev) =>
        prev && stationUpdates[prev.id] ? { ...prev, status: stationUpdates[prev.id] } : prev
      );
      setDrawerStation((prev) =>
        prev && stationUpdates[prev.id] ? { ...prev, status: stationUpdates[prev.id] } : prev
      );
    }
  }, [stationUpdates]);

  const recentlyViewedStations = useMemo(
    () =>
      recentlyViewedIds
        .map((id) => stations.find((s) => s.id === id))
        .filter((s): s is Station => Boolean(s)),
    [recentlyViewedIds, stations]
  );

  const handleToggleConnector = (type: ConnectorType) => {
    setSelectedConnectors((prev) =>
      prev.includes(type) ? prev.filter((t) => t !== type) : [...prev, type]
    );
  };

  const handleToggleOperator = (op: string) => {
    setSelectedOperators((prev) =>
      prev.includes(op) ? prev.filter((o) => o !== op) : [...prev, op]
    );
  };

  const handleToggleStatus = (st: StationStatus) => {
    setSelectedStatuses((prev) =>
      prev.includes(st) ? prev.filter((s) => s !== st) : [...prev, st]
    );
  };

  const handleToggleAmenity = (amenity: string) => {
    setSelectedAmenities((prev) =>
      prev.includes(amenity) ? prev.filter((a) => a !== amenity) : [...prev, amenity]
    );
  };

  const handleClearFilters = () => {
    setSelectedConnectors([]);
    setSelectedOperators([]);
    setMinPowerKw(0);
    setSelectedStatuses([]);
    setSelectedAmenities([]);
    setMaxPrice(0);
    setMinRating(0);
    setOpen24x7(false);
    setAvailableOnly(false);
    setMinFreshness(0);
    setVehicleCategory('all');
    setSortBy('distance');
    setSearchQuery('');
  };

  const handleSelectStationById = async (id: string) => {
    const found = stations.find((s) => s.id === id);
    if (found) {
      handleOpenDetails(found);
      setActiveTab('map');
    } else {
      const fetched = await stationApi.getStationById(id);
      if (fetched) {
        handleOpenDetails(fetched);
        setActiveTab('map');
      }
    }
  };

  const activeBookingsCount = myBookings.filter((b) => b.status === 'CONFIRMED').length;

  return (
    <div className="min-h-screen bg-[#F8FAFC] dark:bg-[#0B1220] text-[#0F172A] dark:text-[#F8FAFC] flex flex-col transition-colors">
      {/* Sticky Header */}
      <Navbar
        activeTab={activeTab}
        onTabChange={setActiveTab}
        onJumpToMap={scrollToMap}
        onOpenAuth={() => setIsAuthOpen(true)}
        onOpenAddStation={() => setIsAddStationOpen(true)}
        onOpenVoice={() => setIsVoiceOpen(true)}
        onOpenAR={() => setIsAROpen(true)}
        onSelectStationById={handleSelectStationById}
        activeBookingsCount={activeBookingsCount}
        recentCheckins={recentCheckins}
      />

      {/* Live Community Status Ticker */}
      <LiveStatusTicker
        onSelectStationById={handleSelectStationById}
        onCheckinsLoaded={setRecentCheckins}
      />

      {/* Main Content */}
      <main className="flex-1">
        {/* EXPLORE & MAP DASHBOARD */}
        {activeTab === 'map' && (
          <div className="page-enter space-y-5">
            <HeroSection
              searchQuery={searchQuery}
              onSearchChange={setSearchQuery}
              onSearchSubmit={scrollToMap}
              onToggleNearMe={handleToggleNearMe}
              isNearMeActive={isNearMeActive}
              onOpenVoice={() => setIsVoiceOpen(true)}
              onSelectStation={handleOpenDetails}
              stations={stations}
            />

            <section
              id="stations-map-view"
              className="max-w-[1440px] mx-auto px-4 sm:px-6 lg:px-8 space-y-4 scroll-mt-20"
            >
              {/* Filters & City Strip */}
              <MapFilters
                searchQuery={searchQuery}
                onSearchChange={setSearchQuery}
                selectedCity={selectedCity.name}
                onCitySelect={handleCitySelect}
                cities={cities}
                selectedConnectors={selectedConnectors}
                onToggleConnector={handleToggleConnector}
                selectedOperators={selectedOperators}
                onToggleOperator={handleToggleOperator}
                minPowerKw={minPowerKw}
                onMinPowerChange={setMinPowerKw}
                selectedStatuses={selectedStatuses}
                onToggleStatus={handleToggleStatus}
                selectedAmenities={selectedAmenities}
                onToggleAmenity={handleToggleAmenity}
                maxPrice={maxPrice}
                onMaxPriceChange={setMaxPrice}
                minRating={minRating}
                onMinRatingChange={setMinRating}
                open24x7={open24x7}
                onToggleOpen24x7={() => setOpen24x7((p) => !p)}
                availableOnly={availableOnly}
                onToggleAvailableOnly={() => setAvailableOnly((p) => !p)}
                minFreshness={minFreshness}
                onMinFreshnessChange={setMinFreshness}
                sortBy={sortBy}
                onSortChange={setSortBy}
                onClearFilters={handleClearFilters}
                vehicleCategory={vehicleCategory}
                onVehicleCategoryChange={setVehicleCategory}
                isNearMeActive={isNearMeActive}
                onToggleNearMe={handleToggleNearMe}
                searchRadiusKm={searchRadiusKm}
                onSearchRadiusChange={setSearchRadiusKm}
                totalStationsCount={stations.length}
                userLocation={userLocation}
              />

              {/* Recently Viewed Strip */}
              {recentlyViewedStations.length > 0 && (
                <div className="flex items-center gap-2 overflow-x-auto no-scrollbar pb-0.5 text-xs">
                  <span className="inline-flex items-center gap-1 text-slate-400 dark:text-slate-500 font-semibold shrink-0">
                    <History className="w-3.5 h-3.5" /> Recent:
                  </span>
                  {recentlyViewedStations.map((st) => (
                    <button
                      key={st.id}
                      type="button"
                      onClick={() => handleOpenDetails(st)}
                      className="px-2.5 py-1 rounded-full bg-white dark:bg-[#151F30] border border-slate-200 dark:border-slate-700/80 text-slate-700 dark:text-slate-300 hover:border-[#059669] text-[11px] font-medium shrink-0 cursor-pointer transition-colors"
                    >
                      {st.name}
                    </button>
                  ))}
                </div>
              )}

              {/* View Mode Switcher */}
              <div className="flex items-center justify-between gap-3">
                <h2 className="text-base sm:text-lg font-bold text-[#0F172A] dark:text-[#F8FAFC]">
                  Nearby Charging Hubs
                </h2>
                <div className="inline-flex items-center bg-white dark:bg-[#151F30] p-1 rounded-full border border-[#E2E8F0] dark:border-slate-700/80 text-xs shadow-sm">
                  <button
                    type="button"
                    onClick={() => setViewMode('split')}
                    className={`hidden lg:inline-flex px-3 py-1 rounded-full items-center gap-1.5 font-semibold transition-all cursor-pointer ${
                      viewMode === 'split'
                        ? 'bg-[#059669] text-white'
                        : 'text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white'
                    }`}
                  >
                    <Columns2 className="w-3.5 h-3.5" />
                    <span>Split</span>
                  </button>
                  <button
                    type="button"
                    onClick={() => setViewMode('map')}
                    className={`px-3 py-1 rounded-full inline-flex items-center gap-1.5 font-semibold transition-all cursor-pointer ${
                      viewMode === 'map'
                        ? 'bg-[#059669] text-white'
                        : 'text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white'
                    }`}
                  >
                    <MapIcon className="w-3.5 h-3.5" />
                    <span>Map</span>
                  </button>
                  <button
                    type="button"
                    onClick={() => setViewMode('list')}
                    className={`px-3 py-1 rounded-full inline-flex items-center gap-1.5 font-semibold transition-all cursor-pointer ${
                      viewMode === 'list'
                        ? 'bg-[#059669] text-white'
                        : 'text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white'
                    }`}
                  >
                    <LayoutGrid className="w-3.5 h-3.5" />
                    <span>List</span>
                  </button>
                </div>
              </div>

              {/* Split 60/40 Layout */}
              {viewMode === 'split' && (
                <div className="grid grid-cols-1 lg:grid-cols-12 gap-5 items-stretch">
                  {/* Left: ~60% Interactive Map */}
                  <div className="lg:col-span-7 h-[460px] lg:h-[640px] lg:sticky lg:top-20">
                    <EVMap
                      stations={stations}
                      selectedStation={selectedStation}
                      onSelectStation={handleSelectStation}
                      onViewDetails={handleOpenDetails}
                      onBookSlot={(st) => setBookingStation(st)}
                      selectedCity={selectedCity}
                      userLocation={userLocation}
                    />
                  </div>

                  {/* Right: ~40% Scrollable Station Cards */}
                  <div className="lg:col-span-5 lg:h-[640px] lg:overflow-y-auto lg:pr-1 space-y-3">
                    {loadingStations ? (
                      Array.from({ length: 4 }).map((_, i) => <StationCardSkeleton key={i} />)
                    ) : stationsError ? (
                      <div className="glass-panel p-8 rounded-2xl text-center space-y-3">
                        <AlertCircle className="w-8 h-8 text-rose-500 mx-auto" />
                        <div className="text-sm font-bold text-slate-900 dark:text-slate-50">
                          Unable to load charging stations
                        </div>
                        <p className="text-xs text-slate-500 dark:text-slate-400">
                          Make sure the backend API is running and reachable.
                        </p>
                        <button
                          type="button"
                          onClick={fetchStations}
                          className="inline-flex items-center gap-1.5 px-4 py-2 rounded-full bg-[#059669] text-white text-xs font-semibold cursor-pointer"
                        >
                          <RefreshCw className="w-3.5 h-3.5" /> Retry
                        </button>
                      </div>
                    ) : stations.length === 0 ? (
                      <div className="glass-panel p-8 rounded-2xl text-center space-y-3">
                        <Search className="w-8 h-8 text-slate-400 mx-auto" />
                        <div className="text-sm font-bold text-slate-900 dark:text-slate-50">
                          No matching charging hubs
                        </div>
                        <p className="text-xs text-slate-500 dark:text-slate-400">
                          Try clearing a few filters or selecting another city.
                        </p>
                        <button
                          type="button"
                          onClick={handleClearFilters}
                          className="px-4 py-2 rounded-full bg-[#059669] text-white text-xs font-semibold cursor-pointer"
                        >
                          Clear Filters
                        </button>
                      </div>
                    ) : (
                      stations.map((st) => (
                        <StationCard
                          key={st.id}
                          station={st}
                          isSelected={selectedStation?.id === st.id}
                          onSelect={handleSelectStation}
                          onViewDetails={handleOpenDetails}
                          onOpenCheckin={(s) => setCheckinStation(s)}
                          onBookSlot={(s) => setBookingStation(s)}
                          userLocation={userLocation}
                        />
                      ))
                    )}
                  </div>
                </div>
              )}

              {viewMode === 'map' && (
                <div className="h-[640px] w-full">
                  <EVMap
                    stations={stations}
                    selectedStation={selectedStation}
                    onSelectStation={handleSelectStation}
                    onViewDetails={handleOpenDetails}
                    onBookSlot={(st) => setBookingStation(st)}
                    selectedCity={selectedCity}
                    userLocation={userLocation}
                  />
                </div>
              )}

              {viewMode === 'list' && (
                <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4">
                  {loadingStations ? (
                    Array.from({ length: 6 }).map((_, i) => <StationCardSkeleton key={i} />)
                  ) : stations.length === 0 ? (
                    <div className="col-span-full glass-panel p-10 rounded-2xl text-center space-y-3">
                      <p className="text-sm font-semibold text-slate-700 dark:text-slate-200">
                        No charging hubs match the current filters.
                      </p>
                      <button
                        type="button"
                        onClick={handleClearFilters}
                        className="px-4 py-2 rounded-full bg-[#059669] text-white text-xs font-semibold cursor-pointer"
                      >
                        Clear Filters
                      </button>
                    </div>
                  ) : (
                    stations.map((st) => (
                      <StationCard
                        key={st.id}
                        station={st}
                        isSelected={selectedStation?.id === st.id}
                        onSelect={handleSelectStation}
                        onViewDetails={handleOpenDetails}
                        onOpenCheckin={(s) => setCheckinStation(s)}
                        onBookSlot={(s) => setBookingStation(s)}
                        userLocation={userLocation}
                      />
                    ))
                  )}
                </div>
              )}
            </section>
          </div>
        )}

        {/* BOOKINGS */}
        {activeTab === 'bookings' && (
          <div className="page-enter">
            <BookingsView
              bookings={myBookings}
              stations={stations}
              initialStation={selectedStation}
              onRefresh={loadMyBookings}
              onBookNew={() => setActiveTab('map')}
              userLocation={userLocation}
            />
          </div>
        )}

        {/* RANGE COPILOT */}
        {activeTab === 'copilot' && (
          <div className="page-enter">
            <RangeCopilot
              onSelectStation={(st) => {
                handleOpenDetails(st);
                setActiveTab('map');
              }}
            />
          </div>
        )}

        {/* SAVINGS CALCULATOR */}
        {activeTab === 'savings' && (
          <div className="page-enter">
            <SavingsCalculator />
          </div>
        )}

        {/* DRAIN SIMULATOR */}
        {activeTab === 'simulator' && (
          <div className="page-enter">
            <IndianDrainSimulator />
          </div>
        )}

        {/* COMMUNITY FEED */}
        {activeTab === 'community' && (
          <div className="page-enter">
            <CommunityFeed />
          </div>
        )}
      </main>

      {/* Slide-over Station Detail Drawer (only when user clicks View Details) */}
      <StationDrawer
        station={drawerStation}
        onClose={() => setDrawerStation(null)}
        onOpenCheckin={(st) => setCheckinStation(st)}
        onBookSlot={(st) => setBookingStation(st)}
        userLocation={userLocation}
      />

      {/* Instant Charging Slot Booking Modal */}
      <BookSlotModal
        station={bookingStation}
        isOpen={!!bookingStation}
        onClose={() => setBookingStation(null)}
        onBookingCreated={() => {
          loadMyBookings();
        }}
        userLocation={userLocation}
      />

      {/* Live Check-in Modal */}
      <CheckinModal
        station={checkinStation}
        isOpen={!!checkinStation}
        onClose={() => setCheckinStation(null)}
        onCheckinSuccess={(newStatus) => {
          if (checkinStation) {
            setStations((prev) =>
              prev.map((s) => (s.id === checkinStation.id ? { ...s, status: newStatus } : s))
            );
            if (selectedStation?.id === checkinStation.id) {
              setSelectedStation((prev) => (prev ? { ...prev, status: newStatus } : null));
            }
            if (drawerStation?.id === checkinStation.id) {
              setDrawerStation((prev) => (prev ? { ...prev, status: newStatus } : null));
            }
            showToast({
              type: 'success',
              title: 'Live status updated',
              message: `Thanks for updating ${checkinStation.name} (+50 XP).`
            });
          }
        }}
      />

      {/* Add Station Modal */}
      <AddStationModal
        isOpen={isAddStationOpen}
        onClose={() => setIsAddStationOpen(false)}
      />

      {/* Voice Search Assistant */}
      <VoiceSearchModal
        isOpen={isVoiceOpen}
        onClose={() => setIsVoiceOpen(false)}
        stations={stations}
        onSelectStation={(st) => {
          handleOpenDetails(st);
          setActiveTab('map');
        }}
      />

      {/* AR Station Finder */}
      <ARStationFinder
        isOpen={isAROpen}
        onClose={() => setIsAROpen(false)}
        stations={stations}
      />

      {/* Phone OTP Login Modal */}
      <PhoneAuthModal
        isOpen={isAuthOpen}
        onClose={() => setIsAuthOpen(false)}
      />

      <Footer />

      {/* Mobile Bottom Navigation */}
      <MobileBottomNav
        activeTab={activeTab}
        onTabChange={setActiveTab}
        onJumpToMap={scrollToMap}
        activeBookingsCount={activeBookingsCount}
      />
    </div>
  );
}

export default App;
