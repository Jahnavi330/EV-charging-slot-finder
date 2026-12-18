import React, { useState, useEffect, useMemo, useRef } from 'react';
import {
  CalendarCheck,
  CalendarDays,
  MapPin,
  Navigation,
  Zap,
  Clock,
  KeyRound,
  XCircle,
  CheckCircle2,
  Car,
  Search,
  Copy,
  Check,
  RefreshCw,
  ShieldCheck,
  Sparkles,
  AlertCircle,
  Map as MapIcon,
  Sun,
  Moon,
  Flame
} from 'lucide-react';
import confetti from 'canvas-confetti';
import { Station, BookableSlot, SlotBooking } from '../../types';
import { bookingsApi, stationApi } from '../../services/api';
import { useAuth } from '../../context/AuthContext';
import { getGoogleMapsDirUrl } from '../../utils/navigation';

interface BookingsViewProps {
  bookings: SlotBooking[];
  stations?: Station[];
  initialStation?: Station | null;
  onRefresh: () => void;
  onBookNew: () => void;
  userLocation?: { lat: number; lng: number } | null;
}

type PeriodFilter = 'ALL' | 'DISCOUNTED' | 'MORNING' | 'SOLAR' | 'EVENING' | 'NIGHT';
type StatusFilter = 'ALL' | 'CONFIRMED' | 'CANCELLED' | 'COMPLETED';

function getLocalDateStr(offsetDays: number): string {
  const d = new Date();
  d.setDate(d.getDate() + offsetDays);
  const year = d.getFullYear();
  const month = String(d.getMonth() + 1).padStart(2, '0');
  const day = String(d.getDate()).padStart(2, '0');
  return `${year}-${month}-${day}`;
}

function getDateChipMeta(offsetDays: number) {
  const d = new Date();
  d.setDate(d.getDate() + offsetDays);
  const value = getLocalDateStr(offsetDays);
  const dayLabel =
    offsetDays === 0
      ? 'Today'
      : offsetDays === 1
      ? 'Tmrw'
      : d.toLocaleDateString('en-IN', { weekday: 'short' });
  const dateLabel = d.toLocaleDateString('en-IN', { day: 'numeric', month: 'short' });
  return { value, dayLabel, dateLabel };
}

function parseSlotEndMinutes(timeSlot: string): number | null {
  // Expected format: "06:00 AM - 07:00 AM"
  const parts = timeSlot.split('-');
  if (parts.length < 2) return null;
  const endPart = parts[1].trim();
  const match = endPart.match(/^(\d{1,2}):(\d{2})\s*(AM|PM)$/i);
  if (!match) return null;
  let hours = parseInt(match[1], 10);
  const minutes = parseInt(match[2], 10);
  const meridiem = match[3].toUpperCase();
  if (meridiem === 'PM' && hours !== 12) hours += 12;
  if (meridiem === 'AM' && hours === 12) hours = 0;
  return hours * 60 + minutes;
}

function matchesPeriod(slot: BookableSlot, filter: PeriodFilter): boolean {
  if (filter === 'ALL') return true;
  if (filter === 'DISCOUNTED') return slot.discountPct > 0;
  const p = slot.period.toLowerCase();
  if (filter === 'MORNING') return p.includes('morning') || p.includes('commute');
  if (filter === 'SOLAR') return p.includes('solar') || p.includes('mid-day');
  if (filter === 'EVENING') return p.includes('afternoon') || p.includes('evening') || p.includes('dinner');
  if (filter === 'NIGHT') return p.includes('night');
  return true;
}

function formatBookingDate(dateStr: string): string {
  const parts = dateStr.split('-');
  if (parts.length !== 3) return dateStr;
  const d = new Date(Number(parts[0]), Number(parts[1]) - 1, Number(parts[2]));
  if (Number.isNaN(d.getTime())) return dateStr;
  return d.toLocaleDateString('en-IN', { weekday: 'short', day: 'numeric', month: 'short' });
}

export const BookingsView: React.FC<BookingsViewProps> = ({
  bookings,
  stations = [],
  initialStation = null,
  onRefresh,
  onBookNew,
  userLocation
}) => {
  const { user, addXp } = useAuth();
  const pickerRef = useRef<HTMLDivElement>(null);

  // Station catalog (falls back to API fetch if parent passes empty list)
  const [fallbackStations, setFallbackStations] = useState<Station[]>([]);
  const [loadingStations, setLoadingStations] = useState(false);
  const [showAllIndia, setShowAllIndia] = useState(false);
  const [stationSearch, setStationSearch] = useState('');
  const [activeStationId, setActiveStationId] = useState<string>(
    initialStation?.id || stations[0]?.id || ''
  );

  // Booking form state
  const [selectedConnectorId, setSelectedConnectorId] = useState<string>('');
  const [bookingDate, setBookingDate] = useState<string>(() => getLocalDateStr(0));
  const [periodFilter, setPeriodFilter] = useState<PeriodFilter>('ALL');
  const [slots, setSlots] = useState<BookableSlot[]>([]);
  const [loadingSlots, setLoadingSlots] = useState(false);
  const [slotsError, setSlotsError] = useState('');
  const [slotsRefreshTick, setSlotsRefreshTick] = useState(0);
  const [selectedTimeSlot, setSelectedTimeSlot] = useState<string>('');
  const [durationMins, setDurationMins] = useState<number>(60);
  const [vehicleNumber, setVehicleNumber] = useState<string>('KA-01-EV-2026');
  const [submitting, setSubmitting] = useState(false);
  const [bookingError, setBookingError] = useState('');
  const [recentConfirmed, setRecentConfirmed] = useState<SlotBooking | null>(null);

  // Passes & History state
  const [statusFilter, setStatusFilter] = useState<StatusFilter>('ALL');
  const [passSearch, setPassSearch] = useState('');
  const [confirmCancelId, setConfirmCancelId] = useState<string | null>(null);
  const [cancellingId, setCancellingId] = useState<string | null>(null);
  const [passFeedback, setPassFeedback] = useState<{ type: 'success' | 'error'; text: string } | null>(null);
  const [copiedKey, setCopiedKey] = useState<string | null>(null);

  const todayStr = useMemo(() => getLocalDateStr(0), []);
  const dateChips = useMemo(() => Array.from({ length: 7 }, (_, i) => getDateChipMeta(i)), []);

  useEffect(() => {
    onRefresh();
  }, []);

  // Load fallback stations when parent has none or user toggles All India
  useEffect(() => {
    if (showAllIndia || stations.length === 0) {
      let active = true;
      setLoadingStations(true);
      stationApi
        .getStations()
        .then((data) => {
          if (active && data) setFallbackStations(data);
        })
        .finally(() => {
          if (active) setLoadingStations(false);
        });
      return () => {
        active = false;
      };
    }
  }, [showAllIndia, stations.length]);

  const availableStations = useMemo(() => {
    const source = showAllIndia || stations.length === 0 ? fallbackStations : stations;
    if (!stationSearch.trim()) return source;
    const q = stationSearch.toLowerCase();
    return source.filter(
      (s) =>
        s.name.toLowerCase().includes(q) ||
        s.operator.toLowerCase().includes(q) ||
        s.address.toLowerCase().includes(q) ||
        s.city.toLowerCase().includes(q)
    );
  }, [stations, fallbackStations, showAllIndia, stationSearch]);

  // Sync only when initialStation prop itself changes
  useEffect(() => {
    if (initialStation?.id) {
      setActiveStationId(initialStation.id);
    }
  }, [initialStation?.id]);

  // Ensure an active station is selected when the list loads or switches scope
  useEffect(() => {
    const source = showAllIndia || stations.length === 0 ? fallbackStations : stations;
    if (source.length === 0) return;
    if (!activeStationId || !source.some((s) => s.id === activeStationId)) {
      const stillKnownInPool = [...stations, ...fallbackStations].some(
        (s) => s.id === activeStationId
      );
      if (!activeStationId || !stillKnownInPool) {
        setActiveStationId(source[0].id);
      }
    }
  }, [stations, fallbackStations, showAllIndia, activeStationId]);

  const activeStation = useMemo(() => {
    const pool = [...stations, ...fallbackStations];
    return pool.find((s) => s.id === activeStationId) || availableStations[0] || null;
  }, [stations, fallbackStations, activeStationId, availableStations]);

  // Sync connector selection when station changes
  useEffect(() => {
    if (!activeStation) return;
    if (!activeStation.connectors.some((c) => c.id === selectedConnectorId)) {
      setSelectedConnectorId(activeStation.connectors[0]?.id || 'c1');
    }
    setBookingError('');
  }, [activeStation, selectedConnectorId]);

  // Fetch live slots whenever station, date, connector, or manual refresh changes
  useEffect(() => {
    if (!activeStation || !selectedConnectorId) return;

    let active = true;
    setLoadingSlots(true);
    setSlotsError('');

    bookingsApi
      .getSlots(activeStation.id, bookingDate, selectedConnectorId)
      .then((res) => {
        if (!active) return;
        const fetched = res.slots || [];
        setSlots(fetched);

        const nowMins = new Date().getHours() * 60 + new Date().getMinutes();
        const isToday = bookingDate === todayStr;

        const isSelectable = (s: BookableSlot) => {
          if (s.availableBays <= 0 || s.isBookedByYou) return false;
          if (isToday) {
            const endMins = parseSlotEndMinutes(s.timeSlot);
            if (endMins !== null && endMins <= nowMins) return false;
          }
          return true;
        };

        setSelectedTimeSlot((prev) => {
          const existing = fetched.find((s) => s.timeSlot === prev);
          if (existing && isSelectable(existing)) return prev;
          const firstAvail = fetched.find(isSelectable);
          return firstAvail ? firstAvail.timeSlot : '';
        });
      })
      .catch(() => {
        if (active) {
          setSlots([]);
          setSlotsError('Could not load live slot availability. Check if the backend API is running.');
        }
      })
      .finally(() => {
        if (active) setLoadingSlots(false);
      });

    return () => {
      active = false;
    };
  }, [activeStation, bookingDate, selectedConnectorId, slotsRefreshTick, todayStr]);

  const activeConn =
    activeStation?.connectors.find((c) => c.id === selectedConnectorId) ||
    activeStation?.connectors[0] ||
    null;

  const selectedSlotObj = slots.find((s) => s.timeSlot === selectedTimeSlot);
  const discountPct = selectedSlotObj?.discountPct || 0;
  const baseRate = activeConn?.pricePerKwh || 18;
  const effectiveRate = Math.round(baseRate * (1 - discountPct / 100) * 100) / 100;
  const estKwh = activeConn
    ? Math.round(Math.min(45, activeConn.powerKw * (durationMins / 60) * 0.72) * 10) / 10
    : 20;
  const baseEstCost = Math.round(estKwh * baseRate + (activeConn?.flatParkingFee || 0));
  const estCost = Math.round(estKwh * effectiveRate + (activeConn?.flatParkingFee || 0));
  const estSavings = Math.max(0, baseEstCost - estCost);

  const nowMins = new Date().getHours() * 60 + new Date().getMinutes();
  const isTodaySelected = bookingDate === todayStr;

  const filteredSlots = useMemo(
    () => slots.filter((s) => matchesPeriod(s, periodFilter)),
    [slots, periodFilter]
  );

  const availableSlotCount = useMemo(
    () =>
      slots.filter((s) => {
        if (s.availableBays <= 0 || s.isBookedByYou) return false;
        if (isTodaySelected) {
          const endMins = parseSlotEndMinutes(s.timeSlot);
          if (endMins !== null && endMins <= nowMins) return false;
        }
        return true;
      }).length,
    [slots, isTodaySelected, nowMins]
  );

  const handleCopy = (key: string, value: string) => {
    if (navigator.clipboard) {
      navigator.clipboard.writeText(value).catch(() => {});
    }
    setCopiedKey(key);
    setTimeout(() => setCopiedKey((prev) => (prev === key ? null : prev)), 1800);
  };

  const handleConfirmBooking = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!activeStation || !activeConn || !selectedTimeSlot) return;

    setSubmitting(true);
    setBookingError('');
    try {
      const res = await bookingsApi.createBooking({
        stationId: activeStation.id,
        connectorId: activeConn.id,
        bookingDate,
        timeSlot: selectedTimeSlot,
        durationMins,
        evModel: user?.evModel || 'Tata Nexon EV Max',
        vehicleNumber: vehicleNumber.trim() || 'KA-01-EV-2026'
      });

      confetti({
        particleCount: 70,
        spread: 60,
        origin: { y: 0.6 },
        colors: ['#059669', '#0284C7', '#D97706']
      });
      addXp(res.xpAwarded || 40);
      setRecentConfirmed(res.booking);
      setPassFeedback({
        type: 'success',
        text: `Reserved ${res.booking.timeSlot} at ${res.booking.stationName} (PIN: ${res.booking.pinCode}).`
      });
      onRefresh();
      setSlotsRefreshTick((t) => t + 1);
    } catch (err: any) {
      setBookingError(
        err?.response?.data?.detail || 'Unable to confirm slot. Please pick another time slot.'
      );
    } finally {
      setSubmitting(false);
    }
  };

  const handleCancel = async (id: string) => {
    setCancellingId(id);
    setPassFeedback(null);
    try {
      await bookingsApi.cancelBooking(id);
      setConfirmCancelId(null);
      setPassFeedback({ type: 'success', text: 'Booking cancelled and bay released back to the grid.' });
      onRefresh();
      setSlotsRefreshTick((t) => t + 1);
    } catch (err: any) {
      setPassFeedback({
        type: 'error',
        text: err?.response?.data?.detail || 'Could not cancel booking right now. Please try again.'
      });
    } finally {
      setCancellingId(null);
    }
  };

  // KPI & Pass list calculations
  const confirmedBookings = bookings.filter((b) => b.status === 'CONFIRMED');
  const cancelledBookings = bookings.filter((b) => b.status === 'CANCELLED');
  const completedBookings = bookings.filter((b) => b.status === 'COMPLETED');
  const totalReservedKwh = Math.round(
    confirmedBookings.reduce((sum, b) => sum + (b.estimatedKwh || 0), 0) * 10
  ) / 10;
  const totalEstSpend = Math.round(
    confirmedBookings.reduce((sum, b) => sum + (b.estimatedCostInr || 0), 0)
  );

  const filteredBookings = useMemo(() => {
    const q = passSearch.trim().toLowerCase();
    return bookings.filter((b) => {
      if (statusFilter !== 'ALL' && b.status !== statusFilter) return false;
      if (!q) return true;
      return (
        b.stationName.toLowerCase().includes(q) ||
        b.bookingCode.toLowerCase().includes(q) ||
        (b.vehicleNumber || '').toLowerCase().includes(q) ||
        b.operator.toLowerCase().includes(q)
      );
    });
  }, [bookings, statusFilter, passSearch]);

  const focusPicker = () => {
    pickerRef.current?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-6 animate-in fade-in">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-end justify-between gap-4 border-b border-slate-200 pb-6">
        <div>
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-50 border border-emerald-200 text-emerald-700 text-xs font-bold mb-2">
            <CalendarCheck className="w-3.5 h-3.5" />
            <span>INSTANT CHARGING SLOTS &amp; DIGITAL PASSES</span>
          </div>
          <h2 className="text-3xl sm:text-4xl font-bold text-slate-900">
            Book Slots &amp; <span className="text-emerald-700">My Passes</span>
          </h2>
          <p className="text-sm text-slate-600 mt-1 max-w-2xl">
            Pick a fast-charging hub, compare live bay availability and off-peak tariffs, and manage all your active charger PINs in one workspace.
          </p>
        </div>

        <div className="flex items-center gap-2.5 flex-wrap">
          <button
            type="button"
            onClick={() => {
              onRefresh();
              setSlotsRefreshTick((t) => t + 1);
            }}
            className="px-4 py-2.5 rounded-2xl bg-white hover:bg-slate-50 border border-slate-200 text-slate-700 font-bold text-xs flex items-center gap-1.5 shadow-sm cursor-pointer transition-colors"
          >
            <RefreshCw className={`w-3.5 h-3.5 text-emerald-600 ${loadingSlots ? 'animate-spin' : ''}`} />
            <span>Refresh Live Bays</span>
          </button>
          <button
            type="button"
            onClick={onBookNew}
            className="px-4 py-2.5 rounded-2xl bg-slate-900 hover:bg-slate-800 text-white font-bold text-xs flex items-center gap-1.5 shadow-sm cursor-pointer transition-colors"
          >
            <MapIcon className="w-3.5 h-3.5 text-emerald-400" />
            <span>Explore on Map</span>
          </button>
        </div>
      </div>

      {/* KPI Strip */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4">
        <div className="glass-card p-4 rounded-2xl border border-emerald-200">
          <div className="text-[11px] font-bold uppercase tracking-wider text-emerald-700 flex items-center gap-1.5">
            <CheckCircle2 className="w-3.5 h-3.5" /> Active Passes
          </div>
          <div className="text-2xl font-bold text-slate-900 mt-1">{confirmedBookings.length}</div>
          <div className="text-[11px] text-slate-500 mt-0.5">
            {cancelledBookings.length} cancelled &bull; {completedBookings.length} completed
          </div>
        </div>

        <div className="glass-card p-4 rounded-2xl border border-slate-200">
          <div className="text-[11px] font-bold uppercase tracking-wider text-sky-700 flex items-center gap-1.5">
            <Zap className="w-3.5 h-3.5" /> Reserved Energy
          </div>
          <div className="text-2xl font-bold text-slate-900 mt-1">{totalReservedKwh} kWh</div>
          <div className="text-[11px] text-slate-500 mt-0.5">Across confirmed reservations</div>
        </div>

        <div className="glass-card p-4 rounded-2xl border border-slate-200">
          <div className="text-[11px] font-bold uppercase tracking-wider text-slate-600 flex items-center gap-1.5">
            <Clock className="w-3.5 h-3.5 text-amber-600" /> Est. Active Spend
          </div>
          <div className="text-2xl font-bold text-slate-900 mt-1">
            ₹{totalEstSpend.toLocaleString('en-IN')}
          </div>
          <div className="text-[11px] text-slate-500 mt-0.5">Includes off-peak discounts</div>
        </div>

        <div className="glass-card p-4 rounded-2xl border border-amber-200 bg-gradient-to-br from-amber-50/60 to-white">
          <div className="text-[11px] font-bold uppercase tracking-wider text-amber-700 flex items-center gap-1.5">
            <Sun className="w-3.5 h-3.5 shrink-0" />
            <span className="truncate">
              {isTodaySelected ? 'Open Slots Today' : `Open (${formatBookingDate(bookingDate)})`}
            </span>
          </div>
          <div className="text-2xl font-bold text-slate-900 mt-1">{availableSlotCount}</div>
          <div className="text-[11px] text-slate-500 mt-0.5 truncate">
            {activeStation ? activeStation.name : 'Select a charging hub'}
          </div>
        </div>
      </div>

      {/* Main Two-Column Dashboard */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
        {/* LEFT COLUMN: Live Station + Time-Slot Picker */}
        <section
          ref={pickerRef}
          className="lg:col-span-7 glass-panel p-5 sm:p-6 rounded-3xl space-y-5 border border-slate-200"
        >
          <div className="flex flex-wrap items-center justify-between gap-2 border-b border-slate-200 pb-4">
            <div>
              <h3 className="text-xl font-bold text-slate-900 flex items-center gap-2">
                <CalendarDays className="w-5 h-5 text-emerald-600" />
                <span>Reserve a Charging Slot</span>
              </h3>
              <p className="text-xs text-slate-500 mt-0.5">
                Live bay counts update directly from the ChargeIndia booking engine.
              </p>
            </div>
            <span className="px-2.5 py-1 rounded-full bg-emerald-50 border border-emerald-200 text-[11px] font-bold text-emerald-700">
              +40 XP per booking
            </span>
          </div>

          {/* Instant Confirmation Callout */}
          {recentConfirmed && (
            <div className="p-4 rounded-2xl bg-gradient-to-br from-emerald-50 via-white to-sky-50 border border-emerald-300 space-y-3 animate-in fade-in">
              <div className="flex items-start justify-between gap-3">
                <div className="flex items-start gap-2.5">
                  <div className="w-9 h-9 rounded-xl bg-emerald-600 text-white flex items-center justify-center shrink-0">
                    <CheckCircle2 className="w-5 h-5" />
                  </div>
                  <div>
                    <div className="text-[11px] font-bold uppercase tracking-wider text-emerald-700">
                      Slot Confirmed &bull; +40 XP Awarded
                    </div>
                    <div className="text-sm font-bold text-slate-900 mt-0.5">
                      {recentConfirmed.stationName}
                    </div>
                    <div className="text-xs text-slate-600">
                      {formatBookingDate(recentConfirmed.bookingDate)} &bull; {recentConfirmed.timeSlot} &bull; Pass{' '}
                      <strong>{recentConfirmed.bookingCode}</strong> &bull; PIN{' '}
                      <strong className="text-emerald-800">{recentConfirmed.pinCode}</strong>
                    </div>
                  </div>
                </div>
                <button
                  type="button"
                  onClick={() => setRecentConfirmed(null)}
                  className="text-xs font-bold text-slate-500 hover:text-slate-800 cursor-pointer"
                >
                  Dismiss
                </button>
              </div>
              <div className="flex flex-wrap gap-2">
                <button
                  type="button"
                  onClick={() => handleCopy('recent-pin', recentConfirmed.pinCode)}
                  className="px-3 py-1.5 rounded-xl bg-white border border-emerald-200 text-emerald-800 text-xs font-bold flex items-center gap-1 cursor-pointer hover:bg-emerald-50"
                >
                  {copiedKey === 'recent-pin' ? <Check className="w-3.5 h-3.5" /> : <Copy className="w-3.5 h-3.5" />}
                  <span>{copiedKey === 'recent-pin' ? 'PIN Copied' : 'Copy PIN'}</span>
                </button>
                <a
                  href={getGoogleMapsDirUrl(
                    recentConfirmed.stationLat,
                    recentConfirmed.stationLng,
                    userLocation
                  )}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="px-3 py-1.5 rounded-xl bg-sky-600 hover:bg-sky-700 text-white text-xs font-bold flex items-center gap-1"
                >
                  <Navigation className="w-3.5 h-3.5" />
                  <span>Navigate Now</span>
                </a>
              </div>
            </div>
          )}

          {/* Step 1: Station Picker */}
          <div className="space-y-2.5">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <label className="text-xs font-bold text-slate-600 uppercase tracking-wider">
                1. Choose Charging Hub
              </label>
              <button
                type="button"
                onClick={() => setShowAllIndia((p) => !p)}
                className="text-[11px] font-bold text-sky-700 hover:text-sky-900 cursor-pointer"
              >
                {showAllIndia ? 'Show Current Map City' : 'Search All India Hubs'}
              </button>
            </div>

            <div className="relative">
              <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={stationSearch}
                onChange={(e) => setStationSearch(e.target.value)}
                placeholder="Search station name, operator, city or area..."
                className="w-full bg-slate-50 border border-slate-200 focus:border-emerald-500 rounded-xl pl-9 pr-3 py-2 text-xs text-slate-900 focus:outline-none"
              />
            </div>

            {loadingStations ? (
              <div className="p-4 text-center text-xs text-slate-500 bg-slate-50 rounded-2xl border border-slate-200">
                Loading charging hubs...
              </div>
            ) : availableStations.length === 0 ? (
              <div className="p-4 text-center text-xs text-slate-500 bg-slate-50 rounded-2xl border border-slate-200 space-y-2">
                <p>No matching hubs found in the current view.</p>
                {!showAllIndia && (
                  <button
                    type="button"
                    onClick={() => setShowAllIndia(true)}
                    className="px-3 py-1.5 rounded-lg bg-emerald-600 text-white font-bold cursor-pointer"
                  >
                    Load All India Stations
                  </button>
                )}
              </div>
            ) : (
              <div className="flex gap-2.5 overflow-x-auto pb-1.5 no-scrollbar">
                {availableStations.slice(0, 12).map((st) => {
                  const isSelected = activeStation?.id === st.id;
                  const maxKw = Math.max(...st.connectors.map((c) => c.powerKw), 30);
                  const minPrice = Math.min(...st.connectors.map((c) => c.pricePerKwh || 18));
                  const stateColor =
                    st.status.state === 'FREE'
                      ? 'bg-emerald-50 text-emerald-700 border-emerald-200'
                      : st.status.state === 'BROKEN' || st.status.state === 'ICED'
                      ? 'bg-rose-50 text-rose-700 border-rose-200'
                      : 'bg-amber-50 text-amber-700 border-amber-200';
                  return (
                    <button
                      key={st.id}
                      type="button"
                      onClick={() => {
                        setActiveStationId(st.id);
                        setRecentConfirmed(null);
                      }}
                      className={`shrink-0 w-56 p-3 rounded-2xl border text-left transition-all cursor-pointer ${
                        isSelected
                          ? 'bg-emerald-50 border-emerald-500 ring-2 ring-emerald-500/20 shadow-sm'
                          : 'bg-white border-slate-200 hover:border-emerald-300'
                      }`}
                    >
                      <div className="flex items-center justify-between gap-1 mb-1">
                        <span className="text-[10px] font-bold text-slate-500 truncate">
                          {st.operator}
                        </span>
                        <span className={`px-1.5 py-0.5 rounded-full text-[9px] font-bold border ${stateColor}`}>
                          {st.status.state}
                        </span>
                      </div>
                      <div className="text-xs font-bold text-slate-900 line-clamp-1">{st.name}</div>
                      <div className="text-[11px] text-slate-500 truncate mt-0.5">
                        {st.city}
                        {st.distanceKm !== undefined ? ` • ${st.distanceKm} km` : ''}
                      </div>
                      <div className="flex items-center justify-between mt-2 pt-1.5 border-t border-slate-200/70 text-[10px] font-bold">
                        <span className="text-slate-700">{maxKw} kW</span>
                        <span className="text-emerald-700">₹{minPrice}/kWh</span>
                      </div>
                    </button>
                  );
                })}
              </div>
            )}

            {activeStation && (
              <div className="p-3 rounded-2xl bg-slate-50 border border-slate-200 flex items-center justify-between gap-3 text-xs">
                <div className="min-w-0">
                  <div className="font-bold text-slate-900 truncate">{activeStation.name}</div>
                  <div className="text-[11px] text-slate-500 flex items-center gap-1 truncate">
                    <MapPin className="w-3 h-3 text-emerald-600 shrink-0" />
                    <span className="truncate">{activeStation.address}</span>
                  </div>
                </div>
                <span className="text-[10px] font-bold px-2 py-1 rounded-lg bg-white border border-slate-200 text-slate-700 shrink-0">
                  {activeStation.operatingHours}
                </span>
              </div>
            )}
          </div>

          <form onSubmit={handleConfirmBooking} className="space-y-5">
            {bookingError && (
              <div className="p-3 rounded-xl bg-rose-50 border border-rose-200 text-xs text-rose-700 font-semibold flex items-center gap-2">
                <AlertCircle className="w-4 h-4 shrink-0" />
                <span>{bookingError}</span>
              </div>
            )}

            {/* Step 2: Connector & Duration */}
            {activeStation && (
              <div className="grid grid-cols-1 sm:grid-cols-12 gap-4">
                <div className="sm:col-span-7 space-y-2">
                  <label className="text-xs font-bold text-slate-600 uppercase tracking-wider block">
                    2. Charging Gun
                  </label>
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                    {activeStation.connectors.map((c) => {
                      const isSelected = c.id === activeConn?.id;
                      return (
                        <button
                          key={c.id}
                          type="button"
                          onClick={() => setSelectedConnectorId(c.id)}
                          className={`p-3 rounded-2xl border text-left transition-all cursor-pointer flex items-center justify-between ${
                            isSelected
                              ? 'bg-emerald-50 border-emerald-500 ring-2 ring-emerald-500/20'
                              : 'bg-white border-slate-200 hover:border-slate-300'
                          }`}
                        >
                          <div>
                            <div className="text-xs font-bold text-slate-900">
                              {c.type} &bull; {c.powerKw} kW
                            </div>
                            <div className="text-[11px] text-slate-500">
                              ₹{c.pricePerKwh}/kWh &bull; {c.totalCount} bay{c.totalCount > 1 ? 's' : ''}
                            </div>
                          </div>
                          <Zap className={`w-4 h-4 ${isSelected ? 'text-emerald-600' : 'text-slate-400'}`} />
                        </button>
                      );
                    })}
                  </div>
                </div>

                <div className="sm:col-span-5 space-y-2">
                  <label className="text-xs font-bold text-slate-600 uppercase tracking-wider block">
                    3. Duration
                  </label>
                  <div className="grid grid-cols-2 gap-2">
                    {[30, 60, 90, 120].map((mins) => (
                      <button
                        key={mins}
                        type="button"
                        onClick={() => setDurationMins(mins)}
                        className={`py-2.5 rounded-xl text-xs font-bold border cursor-pointer transition-all ${
                          durationMins === mins
                            ? 'bg-sky-50 border-sky-500 text-sky-800 ring-2 ring-sky-500/15'
                            : 'bg-white border-slate-200 text-slate-700 hover:border-slate-300'
                        }`}
                      >
                        {mins} min
                      </button>
                    ))}
                  </div>
                </div>
              </div>
            )}

            {/* Step 3: 7-Day Date Strip */}
            <div className="space-y-2">
              <div className="flex items-center justify-between gap-2 flex-wrap">
                <label className="text-xs font-bold text-slate-600 uppercase tracking-wider">
                  4. Pick Date
                </label>
                <input
                  type="date"
                  min={todayStr}
                  value={bookingDate}
                  onChange={(e) => {
                    if (e.target.value) setBookingDate(e.target.value);
                  }}
                  className="bg-slate-50 border border-slate-200 rounded-xl px-2.5 py-1 text-xs text-slate-800 focus:outline-none focus:border-emerald-500"
                />
              </div>

              <div className="grid grid-cols-4 sm:grid-cols-7 gap-2">
                {dateChips.map((chip) => {
                  const isSelected = bookingDate === chip.value;
                  return (
                    <button
                      key={chip.value}
                      type="button"
                      onClick={() => setBookingDate(chip.value)}
                      className={`py-2 px-1 rounded-xl border text-center transition-all cursor-pointer ${
                        isSelected
                          ? 'bg-slate-900 border-slate-900 text-white shadow-sm'
                          : 'bg-white border-slate-200 text-slate-700 hover:border-emerald-400'
                      }`}
                    >
                      <div className={`text-[10px] font-bold ${isSelected ? 'text-emerald-300' : 'text-slate-500'}`}>
                        {chip.dayLabel}
                      </div>
                      <div className="text-xs font-bold mt-0.5">{chip.dateLabel}</div>
                    </button>
                  );
                })}
              </div>
            </div>

            {/* Step 4: Time Slot Grid */}
            <div className="space-y-3">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <label className="text-xs font-bold text-slate-600 uppercase tracking-wider flex items-center gap-1.5">
                  <Clock className="w-3.5 h-3.5 text-emerald-600" />
                  <span>5. Live Time Slots ({filteredSlots.length})</span>
                </label>
                <span className="text-[11px] text-emerald-700 font-bold flex items-center gap-1">
                  <Moon className="w-3 h-3" /> Save up to 15% on Solar &amp; Night slots
                </span>
              </div>

              {/* Period Filter Chips */}
              <div className="flex items-center gap-1.5 overflow-x-auto pb-1 no-scrollbar text-[11px]">
                {(
                  [
                    { id: 'ALL', label: 'All Slots' },
                    { id: 'DISCOUNTED', label: 'Discounted (-10% to 15%)' },
                    { id: 'MORNING', label: 'Morning' },
                    { id: 'SOLAR', label: 'Solar Saver' },
                    { id: 'EVENING', label: 'Evening Rush' },
                    { id: 'NIGHT', label: 'Night Eco' }
                  ] as const
                ).map((chip) => (
                  <button
                    key={chip.id}
                    type="button"
                    onClick={() => setPeriodFilter(chip.id)}
                    className={`px-2.5 py-1 rounded-lg border shrink-0 font-bold cursor-pointer transition-all ${
                      periodFilter === chip.id
                        ? 'bg-emerald-600 border-emerald-600 text-white'
                        : 'bg-slate-50 border-slate-200 text-slate-600 hover:border-slate-300'
                    }`}
                  >
                    {chip.label}
                  </button>
                ))}
              </div>

              {/* Availability Legend */}
              <div className="flex flex-wrap items-center gap-3 text-[10px] text-slate-500 font-semibold">
                <span className="flex items-center gap-1">
                  <span className="w-2 h-2 rounded-full bg-emerald-500" /> Available
                </span>
                <span className="flex items-center gap-1">
                  <span className="w-2 h-2 rounded-full bg-amber-500" /> Fast Filling (1 bay left)
                </span>
                <span className="flex items-center gap-1">
                  <span className="w-2 h-2 rounded-full bg-slate-300" /> Full / Passed
                </span>
                <span className="flex items-center gap-1">
                  <span className="w-2 h-2 rounded-full bg-sky-500" /> Booked by You
                </span>
              </div>

              {loadingSlots ? (
                <div className="p-8 text-center text-xs text-slate-500 bg-slate-50 rounded-2xl border border-slate-200">
                  Checking real-time bay availability for {formatBookingDate(bookingDate)}...
                </div>
              ) : slotsError ? (
                <div className="p-5 rounded-2xl bg-rose-50 border border-rose-200 text-center space-y-2">
                  <p className="text-xs text-rose-700 font-semibold">{slotsError}</p>
                  <button
                    type="button"
                    onClick={() => setSlotsRefreshTick((t) => t + 1)}
                    className="px-3.5 py-1.5 rounded-xl bg-rose-600 text-white text-xs font-bold cursor-pointer"
                  >
                    Retry
                  </button>
                </div>
              ) : filteredSlots.length === 0 ? (
                <div className="p-6 text-center text-xs text-slate-500 bg-slate-50 rounded-2xl border border-slate-200">
                  No slots match this time-of-day filter. Try selecting &ldquo;All Slots&rdquo;.
                </div>
              ) : (
                <div className="grid grid-cols-2 sm:grid-cols-3 gap-2 max-h-72 overflow-y-auto pr-1">
                  {filteredSlots.map((slot) => {
                    const endMins = parseSlotEndMinutes(slot.timeSlot);
                    const isPast = isTodaySelected && endMins !== null && endMins <= nowMins;
                    const isDisabled = slot.availableBays <= 0 || slot.isBookedByYou || isPast;
                    const isSelected = selectedTimeSlot === slot.timeSlot && !isDisabled;
                    const isFastFilling = slot.state === 'FAST_FILLING' && !isDisabled;

                    return (
                      <button
                        key={slot.timeSlot}
                        type="button"
                        disabled={isDisabled}
                        onClick={() => setSelectedTimeSlot(slot.timeSlot)}
                        className={`p-2.5 rounded-xl border text-left transition-all relative ${
                          slot.isBookedByYou
                            ? 'bg-sky-50 border-sky-200 text-sky-800 cursor-not-allowed'
                            : isPast || slot.availableBays <= 0
                            ? 'bg-slate-100 border-slate-200 text-slate-400 cursor-not-allowed opacity-70'
                            : isSelected
                            ? 'bg-emerald-600 border-emerald-600 text-white shadow-md cursor-pointer'
                            : isFastFilling
                            ? 'bg-amber-50/70 border-amber-300 hover:border-amber-500 text-slate-900 cursor-pointer'
                            : 'bg-white border-slate-200 hover:border-emerald-400 text-slate-900 cursor-pointer'
                        }`}
                      >
                        <div className="flex items-start justify-between gap-1">
                          <span className="text-xs font-bold leading-tight">{slot.timeSlot}</span>
                          {isFastFilling && !isSelected && (
                            <Flame className="w-3 h-3 text-amber-600 shrink-0 mt-0.5" />
                          )}
                        </div>
                        <div
                          className={`text-[10px] mt-0.5 ${
                            isSelected ? 'text-emerald-100' : 'text-slate-500'
                          }`}
                        >
                          {slot.period}
                        </div>
                        <div className="flex items-center justify-between mt-1.5 text-[10px] font-bold">
                          <span
                            className={
                              isSelected
                                ? 'text-white'
                                : slot.isBookedByYou
                                ? 'text-sky-700'
                                : isFastFilling
                                ? 'text-amber-700'
                                : 'text-slate-600'
                            }
                          >
                            {slot.isBookedByYou
                              ? 'Booked by You'
                              : isPast
                              ? 'Passed'
                              : slot.availableBays === 0
                              ? 'Full'
                              : `${slot.availableBays}/${slot.totalBays} free`}
                          </span>
                          {slot.discountPct > 0 && !isDisabled && (
                            <span
                              className={`px-1.5 py-0.5 rounded font-bold ${
                                isSelected
                                  ? 'bg-white/20 text-white'
                                  : 'bg-emerald-50 text-emerald-700 border border-emerald-200'
                              }`}
                            >
                              -{slot.discountPct}%
                            </span>
                          )}
                        </div>
                      </button>
                    );
                  })}
                </div>
              )}
            </div>

            {/* Vehicle & Estimate Footer */}
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 p-4 rounded-2xl bg-slate-50 border border-slate-200 items-center">
              <div>
                <label className="text-[11px] font-bold text-slate-500 uppercase flex items-center gap-1 mb-1">
                  <Car className="w-3.5 h-3.5 text-sky-600" />
                  <span>Vehicle Reg. No &bull; {user?.evModel || 'Tata Nexon EV Max'}</span>
                </label>
                <input
                  type="text"
                  value={vehicleNumber}
                  onChange={(e) => setVehicleNumber(e.target.value.toUpperCase())}
                  placeholder="KA-01-EV-2026"
                  className="w-full bg-white border border-slate-200 rounded-xl px-3 py-2 text-xs font-bold text-slate-900 focus:outline-none focus:border-emerald-500"
                />
              </div>

              <div className="text-left sm:text-right space-y-0.5">
                <div className="text-[11px] text-slate-500 uppercase">Estimated Charge &amp; Bill</div>
                <div className="text-xl font-bold text-slate-900">
                  ₹{estCost.toLocaleString('en-IN')}{' '}
                  <span className="text-xs font-normal text-slate-600">
                    (~{estKwh} kWh @ ₹{effectiveRate}/kWh)
                  </span>
                </div>
                <div className="text-[10px] text-emerald-700 font-semibold flex items-center sm:justify-end gap-1">
                  <ShieldCheck className="w-3 h-3" />
                  <span>
                    {estSavings > 0
                      ? `Saving ₹${estSavings} off-peak • Free cancellation`
                      : 'Free cancellation anytime'}
                  </span>
                </div>
              </div>
            </div>

            <button
              type="submit"
              disabled={submitting || !activeStation || !selectedTimeSlot}
              className="w-full py-3.5 rounded-2xl bg-gradient-to-r from-emerald-600 to-sky-600 text-white font-bold text-sm shadow-lg shadow-emerald-600/20 hover:scale-[1.01] active:scale-[0.99] transition-all flex items-center justify-center gap-2 cursor-pointer disabled:opacity-50 disabled:hover:scale-100"
            >
              <Sparkles className="w-4 h-4" />
              <span>
                {submitting
                  ? 'Reserving Charging Bay...'
                  : selectedTimeSlot
                  ? `Confirm ${formatBookingDate(bookingDate)} • ${selectedTimeSlot} (+40 XP)`
                  : 'Select an Available Time Slot'}
              </span>
            </button>
          </form>
        </section>

        {/* RIGHT COLUMN: My Booking Passes & History */}
        <section className="lg:col-span-5 space-y-4 lg:sticky lg:top-20">
          <div className="glass-panel p-5 rounded-3xl space-y-4 border border-slate-200">
            <div className="flex items-center justify-between gap-2">
              <div>
                <h3 className="text-lg font-bold text-slate-900 flex items-center gap-2">
                  <KeyRound className="w-4 h-4 text-emerald-600" />
                  <span>My Booking Passes</span>
                </h3>
                <p className="text-[11px] text-slate-500">
                  {bookings.length} total reservation{bookings.length === 1 ? '' : 's'}
                </p>
              </div>
              <span className="px-2.5 py-1 rounded-full bg-slate-900 text-white text-[11px] font-bold">
                {confirmedBookings.length} Active
              </span>
            </div>

            {/* Pass Search */}
            <div className="relative">
              <Search className="w-3.5 h-3.5 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={passSearch}
                onChange={(e) => setPassSearch(e.target.value)}
                placeholder="Filter by code, hub, or plate..."
                className="w-full bg-slate-50 border border-slate-200 focus:border-emerald-500 rounded-xl pl-8 pr-3 py-2 text-xs text-slate-900 focus:outline-none"
              />
            </div>

            {/* Status Filter Tabs */}
            <div className="grid grid-cols-4 gap-1 bg-slate-100 p-1 rounded-xl text-[11px]">
              {(
                [
                  { id: 'ALL', label: `All (${bookings.length})` },
                  { id: 'CONFIRMED', label: `Active (${confirmedBookings.length})` },
                  { id: 'CANCELLED', label: `Cancelled (${cancelledBookings.length})` },
                  { id: 'COMPLETED', label: `Done (${completedBookings.length})` }
                ] as const
              ).map((tab) => (
                <button
                  key={tab.id}
                  type="button"
                  onClick={() => setStatusFilter(tab.id)}
                  className={`py-1.5 px-1 rounded-lg font-bold transition-all cursor-pointer truncate ${
                    statusFilter === tab.id
                      ? 'bg-white text-slate-900 shadow-sm'
                      : 'text-slate-600 hover:text-slate-900'
                  }`}
                >
                  {tab.label}
                </button>
              ))}
            </div>

            {/* Feedback Banner */}
            {passFeedback && (
              <div
                className={`p-3 rounded-xl border text-xs font-semibold flex items-center justify-between gap-2 ${
                  passFeedback.type === 'success'
                    ? 'bg-emerald-50 border-emerald-200 text-emerald-800'
                    : 'bg-rose-50 border-rose-200 text-rose-700'
                }`}
              >
                <span>{passFeedback.text}</span>
                <button
                  type="button"
                  onClick={() => setPassFeedback(null)}
                  className="text-[11px] opacity-70 hover:opacity-100 cursor-pointer shrink-0"
                >
                  ✕
                </button>
              </div>
            )}

            {/* Pass Cards */}
            {filteredBookings.length === 0 ? (
              <div className="py-10 px-4 text-center space-y-3 bg-slate-50 rounded-2xl border border-dashed border-slate-300">
                <div className="w-12 h-12 mx-auto rounded-2xl bg-emerald-50 border border-emerald-200 flex items-center justify-center text-emerald-600">
                  <CalendarCheck className="w-6 h-6" />
                </div>
                <div className="text-sm font-bold text-slate-900">
                  {bookings.length === 0 ? 'No Slot Passes Yet' : 'No Matching Passes'}
                </div>
                <p className="text-xs text-slate-500 max-w-xs mx-auto">
                  {bookings.length === 0
                    ? 'Choose a charging hub and time slot on the left to reserve your first guaranteed bay.'
                    : 'Try clearing your search or switching the status filter above.'}
                </p>
                {bookings.length === 0 && (
                  <button
                    type="button"
                    onClick={focusPicker}
                    className="px-4 py-2 rounded-xl bg-emerald-600 text-white text-xs font-bold cursor-pointer lg:hidden"
                  >
                    Pick a Slot Above
                  </button>
                )}
              </div>
            ) : (
              <div className="space-y-3 max-h-[680px] overflow-y-auto pr-1">
                {filteredBookings.map((bkg) => {
                  const isConfirmed = bkg.status === 'CONFIRMED';
                  const isCompleted = bkg.status === 'COMPLETED';
                  const isAskingCancel = confirmCancelId === bkg.id;

                  return (
                    <div
                      key={bkg.id}
                      className={`p-4 rounded-2xl border space-y-3 transition-all ${
                        isConfirmed
                          ? 'bg-gradient-to-br from-white to-emerald-50/40 border-emerald-200 shadow-sm'
                          : isCompleted
                          ? 'bg-white border-sky-200'
                          : 'bg-slate-50 border-slate-200 opacity-80'
                      }`}
                    >
                      <div className="flex items-start justify-between gap-2.5">
                        <div className="min-w-0">
                          <div className="flex items-center gap-1.5 flex-wrap">
                            <button
                              type="button"
                              onClick={() => handleCopy(`code-${bkg.id}`, bkg.bookingCode)}
                              title="Copy booking code"
                              className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-slate-100 hover:bg-slate-200 border border-slate-200 text-slate-700 inline-flex items-center gap-1 cursor-pointer"
                            >
                              <span>{bkg.bookingCode}</span>
                              {copiedKey === `code-${bkg.id}` ? (
                                <Check className="w-2.5 h-2.5 text-emerald-600" />
                              ) : (
                                <Copy className="w-2.5 h-2.5 text-slate-400" />
                              )}
                            </button>
                            <span
                              className={`px-2 py-0.5 rounded-full text-[10px] font-bold border inline-flex items-center gap-1 ${
                                isConfirmed
                                  ? 'bg-emerald-50 text-emerald-700 border-emerald-200'
                                  : isCompleted
                                  ? 'bg-sky-50 text-sky-700 border-sky-200'
                                  : 'bg-rose-50 text-rose-700 border-rose-200'
                              }`}
                            >
                              {isConfirmed || isCompleted ? (
                                <CheckCircle2 className="w-2.5 h-2.5" />
                              ) : (
                                <XCircle className="w-2.5 h-2.5" />
                              )}
                              {bkg.status}
                            </span>
                          </div>
                          <h4 className="text-sm font-bold text-slate-900 mt-1.5 leading-snug">
                            {bkg.stationName}
                          </h4>
                          <p className="text-[11px] text-slate-500 flex items-center gap-1 mt-0.5 truncate">
                            <MapPin className="w-3 h-3 text-emerald-600 shrink-0" />
                            <span className="truncate">{bkg.stationAddress}</span>
                          </p>
                        </div>

                        {isConfirmed && (
                          <button
                            type="button"
                            onClick={() => handleCopy(`pin-${bkg.id}`, bkg.pinCode)}
                            title="Click to copy Charger PIN"
                            className="px-2.5 py-2 rounded-xl bg-emerald-50 hover:bg-emerald-100 border border-emerald-200 text-center shrink-0 cursor-pointer transition-colors"
                          >
                            <div className="text-[9px] uppercase text-emerald-700 font-bold flex items-center justify-center gap-0.5">
                              <KeyRound className="w-2.5 h-2.5" />
                              <span>{copiedKey === `pin-${bkg.id}` ? 'Copied' : 'PIN'}</span>
                            </div>
                            <div className="text-lg font-bold text-emerald-800 leading-none mt-0.5">
                              {bkg.pinCode}
                            </div>
                          </button>
                        )}
                      </div>

                      {/* Slot Telemetry */}
                      <div className="grid grid-cols-3 gap-2 p-2.5 rounded-xl bg-white/90 border border-slate-200 text-[11px]">
                        <div>
                          <div className="text-[9px] text-slate-400 font-bold uppercase">Date &amp; Slot</div>
                          <div className="font-bold text-slate-900">{formatBookingDate(bkg.bookingDate)}</div>
                          <div className="text-[10px] text-emerald-700 font-semibold leading-tight">
                            {bkg.timeSlot}
                          </div>
                        </div>
                        <div>
                          <div className="text-[9px] text-slate-400 font-bold uppercase">Connector</div>
                          <div className="font-bold text-slate-900">
                            {bkg.connectorType} ({bkg.powerKw}kW)
                          </div>
                          <div className="text-[10px] text-slate-500">{bkg.durationMins} mins</div>
                        </div>
                        <div className="text-right">
                          <div className="text-[9px] text-slate-400 font-bold uppercase">Est. Bill</div>
                          <div className="font-bold text-slate-900 text-sm">₹{bkg.estimatedCostInr}</div>
                          <div className="text-[10px] text-slate-500">~{bkg.estimatedKwh} kWh</div>
                        </div>
                      </div>

                      {/* Vehicle + Actions */}
                      <div className="flex flex-wrap items-center justify-between gap-2 pt-0.5">
                        <span className="text-[11px] text-slate-600 flex items-center gap-1 min-w-0 truncate">
                          <Car className="w-3.5 h-3.5 text-sky-600 shrink-0" />
                          <span className="truncate">
                            {bkg.evModel} &bull; <strong>{bkg.vehicleNumber || 'EV'}</strong>
                          </span>
                        </span>

                        <div className="flex items-center gap-1.5 shrink-0">
                          {isConfirmed && !isAskingCancel && (
                            <button
                              type="button"
                              onClick={() => setConfirmCancelId(bkg.id)}
                              className="px-2.5 py-1.5 rounded-xl bg-rose-50 hover:bg-rose-100 text-rose-700 border border-rose-200 text-[11px] font-bold cursor-pointer"
                            >
                              Cancel
                            </button>
                          )}
                          {isConfirmed && isAskingCancel && (
                            <>
                              <button
                                type="button"
                                onClick={() => setConfirmCancelId(null)}
                                className="px-2 py-1.5 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 text-[11px] font-bold cursor-pointer"
                              >
                                Keep
                              </button>
                              <button
                                type="button"
                                onClick={() => handleCancel(bkg.id)}
                                disabled={cancellingId === bkg.id}
                                className="px-2.5 py-1.5 rounded-xl bg-rose-600 hover:bg-rose-700 text-white text-[11px] font-bold cursor-pointer disabled:opacity-50"
                              >
                                {cancellingId === bkg.id ? 'Cancelling...' : 'Confirm'}
                              </button>
                            </>
                          )}
                          <a
                            href={getGoogleMapsDirUrl(bkg.stationLat, bkg.stationLng, userLocation)}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="px-2.5 py-1.5 rounded-xl bg-gradient-to-r from-sky-600 to-emerald-600 text-white text-[11px] font-bold inline-flex items-center gap-1 shadow-sm"
                          >
                            <Navigation className="w-3 h-3" />
                            <span>Maps</span>
                          </a>
                        </div>
                      </div>
                    </div>
                  );
                })}
              </div>
            )}
          </div>
        </section>
      </div>
    </div>
  );
};
