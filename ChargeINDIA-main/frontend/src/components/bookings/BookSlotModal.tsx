import React, { useState, useEffect } from 'react';
import {
  X,
  Calendar,
  Clock,
  Zap,
  CheckCircle2,
  Navigation,
  Sparkles,
  ShieldCheck,
  Car,
  KeyRound,
  Copy,
  Check
} from 'lucide-react';
import confetti from 'canvas-confetti';
import { Station, BookableSlot, SlotBooking } from '../../types';
import { bookingsApi } from '../../services/api';
import { useAuth } from '../../context/AuthContext';
import { useToast } from '../../context/ToastContext';
import { getGoogleMapsDirUrl } from '../../utils/navigation';

interface BookSlotModalProps {
  station: Station | null;
  isOpen: boolean;
  onClose: () => void;
  onBookingCreated: (booking: SlotBooking) => void;
  userLocation?: { lat: number; lng: number } | null;
}

function getLocalDateStr(offsetDays: number): string {
  const d = new Date();
  d.setDate(d.getDate() + offsetDays);
  const year = d.getFullYear();
  const month = String(d.getMonth() + 1).padStart(2, '0');
  const day = String(d.getDate()).padStart(2, '0');
  return `${year}-${month}-${day}`;
}

export const BookSlotModal: React.FC<BookSlotModalProps> = ({
  station,
  isOpen,
  onClose,
  onBookingCreated,
  userLocation
}) => {
  const { user, addXp } = useAuth();
  const { showToast } = useToast();
  const [selectedConnectorId, setSelectedConnectorId] = useState<string>('');
  const [bookingDate, setBookingDate] = useState<string>(() => getLocalDateStr(0));
  const [slots, setSlots] = useState<BookableSlot[]>([]);
  const [selectedTimeSlot, setSelectedTimeSlot] = useState<string>('');
  const [durationMins, setDurationMins] = useState<number>(60);
  const [vehicleNumber, setVehicleNumber] = useState<string>('KA-01-EV-2026');
  const [loadingSlots, setLoadingSlots] = useState<boolean>(false);
  const [submitting, setSubmitting] = useState<boolean>(false);
  const [errorMsg, setErrorMsg] = useState<string>('');
  const [confirmedBooking, setConfirmedBooking] = useState<SlotBooking | null>(null);
  const [copiedPin, setCopiedPin] = useState(false);

  useEffect(() => {
    if (isOpen && station) {
      setConfirmedBooking(null);
      setErrorMsg('');
      setCopiedPin(false);
      const firstConn = station.connectors[0]?.id || 'c1';
      setSelectedConnectorId(firstConn);
      setBookingDate(getLocalDateStr(0));
    }
  }, [isOpen, station]);

  useEffect(() => {
    if (!isOpen || !station || !selectedConnectorId) return;

    let active = true;
    setLoadingSlots(true);
    setErrorMsg('');

    bookingsApi
      .getSlots(station.id, bookingDate, selectedConnectorId)
      .then((res) => {
        if (!active) return;
        const list = res.slots || [];
        setSlots(list);
        const firstAvail = list.find((s) => s.availableBays > 0 && !s.isBookedByYou);
        setSelectedTimeSlot(firstAvail ? firstAvail.timeSlot : '');
      })
      .catch(() => {
        if (active) setErrorMsg('Could not load live slots. Please try again.');
      })
      .finally(() => {
        if (active) setLoadingSlots(false);
      });

    return () => {
      active = false;
    };
  }, [isOpen, station, bookingDate, selectedConnectorId]);

  if (!isOpen || !station) return null;

  const activeConn =
    station.connectors.find((c) => c.id === selectedConnectorId) || station.connectors[0];
  const selectedSlotObj = slots.find((s) => s.timeSlot === selectedTimeSlot);
  const discountPct = selectedSlotObj?.discountPct || 0;
  const effectiveRate = activeConn
    ? Math.round(activeConn.pricePerKwh * (1 - discountPct / 100) * 100) / 100
    : 18;
  const estKwh = activeConn
    ? Math.round(Math.min(45, activeConn.powerKw * (durationMins / 60) * 0.72) * 10) / 10
    : 20;
  const estCost = Math.round(estKwh * effectiveRate + (activeConn?.flatParkingFee || 0));

  const handleConfirmBooking = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!selectedTimeSlot || !activeConn) return;

    setSubmitting(true);
    setErrorMsg('');
    try {
      const res = await bookingsApi.createBooking({
        stationId: station.id,
        connectorId: activeConn.id,
        bookingDate,
        timeSlot: selectedTimeSlot,
        durationMins,
        evModel: user?.evModel || 'Tata Nexon EV Max',
        vehicleNumber
      });

      confetti({
        particleCount: 70,
        spread: 60,
        origin: { y: 0.6 },
        colors: ['#059669', '#06B6D4', '#F59E0B']
      });
      addXp(res.xpAwarded || 40);
      setConfirmedBooking(res.booking);
      onBookingCreated(res.booking);
      showToast({
        type: 'success',
        title: 'Charging Slot Confirmed',
        message: `${res.booking.timeSlot} at ${station.name} • PIN ${res.booking.pinCode}`
      });
    } catch (err: any) {
      const detail = err?.response?.data?.detail || 'Unable to confirm slot. Try another time.';
      setErrorMsg(detail);
      showToast({ type: 'error', title: 'Booking Failed', message: detail });
    } finally {
      setSubmitting(false);
    }
  };

  const handleCopyPin = (pin: string) => {
    navigator.clipboard?.writeText(pin).catch(() => {});
    setCopiedPin(true);
    showToast({ type: 'info', title: 'Charger PIN copied', message: `PIN ${pin} is ready to paste.` });
    window.setTimeout(() => setCopiedPin(false), 1800);
  };

  const todayStr = getLocalDateStr(0);
  const tomorrowStr = getLocalDateStr(1);

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/55 backdrop-blur-sm"
      onClick={onClose}
    >
      <div
        onClick={(e) => e.stopPropagation()}
        className="relative w-full max-w-2xl max-h-[92vh] bg-white dark:bg-[#151F30] border border-slate-200 dark:border-slate-700/80 rounded-3xl shadow-2xl flex flex-col overflow-hidden modal-enter"
      >
        {/* Header */}
        <div className="px-6 py-5 border-b border-slate-200 dark:border-slate-800 bg-slate-50/80 dark:bg-[#0B1220]/60 flex items-start justify-between gap-4">
          <div className="min-w-0">
            <div className="inline-flex items-center gap-1.5 text-[11px] font-semibold text-[#059669] dark:text-[#10B981] uppercase tracking-wider mb-1">
              <Calendar className="w-3.5 h-3.5" />
              <span>Reserve Charging Bay</span>
            </div>
            <h3 className="text-xl font-bold text-slate-900 dark:text-slate-50 leading-tight truncate">
              {station.name}
            </h3>
            <p className="text-xs text-slate-500 dark:text-slate-400 mt-0.5 truncate">
              {station.operator} &bull; {station.address}
            </p>
          </div>

          <button
            type="button"
            onClick={onClose}
            aria-label="Close booking modal"
            className="p-2 rounded-xl bg-white dark:bg-slate-800 hover:bg-slate-100 dark:hover:bg-slate-700 border border-slate-200 dark:border-slate-700 text-slate-500 dark:text-slate-300 cursor-pointer"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {/* Body */}
        <div className="flex-1 overflow-y-auto p-6 space-y-5">
          {confirmedBooking ? (
            <div className="space-y-5 modal-enter">
              <div className="p-6 rounded-3xl bg-gradient-to-br from-emerald-50 via-white to-cyan-50 dark:from-emerald-500/15 dark:via-[#151F30] dark:to-cyan-500/10 border border-emerald-200 dark:border-emerald-500/30 text-center space-y-3">
                <div className="w-14 h-14 mx-auto rounded-2xl bg-gradient-to-br from-[#059669] to-[#06B6D4] text-white flex items-center justify-center shadow-md">
                  <CheckCircle2 className="w-8 h-8" />
                </div>
                <div className="text-xs font-semibold uppercase tracking-widest text-[#059669] dark:text-[#10B981]">
                  Booking Confirmed &bull; +40 XP Awarded
                </div>
                <h4 className="text-xl font-bold text-slate-900 dark:text-slate-50">
                  {confirmedBooking.bookingDate} &bull; {confirmedBooking.timeSlot}
                </h4>

                <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 pt-2 text-left">
                  <div className="p-3 rounded-2xl bg-white dark:bg-[#0B1220] border border-slate-200 dark:border-slate-800">
                    <div className="text-[10px] font-semibold uppercase text-slate-400">Booking Pass</div>
                    <div className="text-base font-bold text-slate-900 dark:text-slate-50">
                      {confirmedBooking.bookingCode}
                    </div>
                  </div>
                  <button
                    type="button"
                    onClick={() => handleCopyPin(confirmedBooking.pinCode)}
                    className="p-3 rounded-2xl bg-white dark:bg-[#0B1220] border border-emerald-300 dark:border-emerald-500/40 text-left cursor-pointer hover:bg-emerald-50/50 dark:hover:bg-emerald-500/10 transition-colors"
                  >
                    <div className="text-[10px] font-semibold uppercase text-[#059669] dark:text-[#10B981] flex items-center justify-between">
                      <span className="inline-flex items-center gap-1">
                        <KeyRound className="w-3 h-3" /> Charger PIN
                      </span>
                      {copiedPin ? <Check className="w-3 h-3" /> : <Copy className="w-3 h-3" />}
                    </div>
                    <div className="text-xl font-bold text-[#059669] dark:text-[#10B981]">
                      {confirmedBooking.pinCode}
                    </div>
                  </button>
                  <div className="p-3 rounded-2xl bg-white dark:bg-[#0B1220] border border-slate-200 dark:border-slate-800">
                    <div className="text-[10px] font-semibold uppercase text-slate-400">Est. Bill</div>
                    <div className="text-base font-bold text-slate-900 dark:text-slate-50">
                      ₹{confirmedBooking.estimatedCostInr}{' '}
                      <span className="text-xs font-normal text-slate-500">
                        (~{confirmedBooking.estimatedKwh} kWh)
                      </span>
                    </div>
                  </div>
                </div>
              </div>

              <div className="flex flex-col sm:flex-row gap-3">
                <a
                  href={getGoogleMapsDirUrl(
                    confirmedBooking.stationLat,
                    confirmedBooking.stationLng,
                    userLocation
                  )}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="flex-1 py-3 rounded-2xl bg-gradient-to-r from-[#059669] to-[#06B6D4] text-white font-semibold text-sm flex items-center justify-center gap-2 shadow-sm hover:opacity-95"
                >
                  <Navigation className="w-4 h-4" />
                  <span>Get Directions</span>
                </a>
                <button
                  type="button"
                  onClick={onClose}
                  className="px-6 py-3 rounded-2xl bg-slate-100 dark:bg-slate-800 hover:bg-slate-200 dark:hover:bg-slate-700 text-slate-800 dark:text-slate-100 font-semibold text-sm cursor-pointer"
                >
                  Done
                </button>
              </div>
            </div>
          ) : (
            <form onSubmit={handleConfirmBooking} className="space-y-5">
              {errorMsg && (
                <div className="p-3 rounded-xl bg-rose-50 dark:bg-rose-500/15 border border-rose-200 dark:border-rose-500/30 text-xs text-rose-700 dark:text-rose-300 font-semibold">
                  {errorMsg}
                </div>
              )}

              {/* Connector */}
              <div>
                <label className="text-[11px] font-semibold text-slate-500 dark:text-slate-400 uppercase tracking-wider block mb-2">
                  1. Connector Type
                </label>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                  {station.connectors.map((c) => {
                    const isSelected = c.id === selectedConnectorId;
                    return (
                      <button
                        key={c.id}
                        type="button"
                        onClick={() => setSelectedConnectorId(c.id)}
                        className={`p-3.5 rounded-2xl border text-left transition-all cursor-pointer flex items-center justify-between ${
                          isSelected
                            ? 'bg-emerald-50 dark:bg-emerald-500/15 border-[#059669] dark:border-[#10B981] ring-2 ring-emerald-500/20'
                            : 'bg-slate-50 dark:bg-[#0B1220] border-slate-200 dark:border-slate-800 hover:border-slate-300 dark:hover:border-slate-600'
                        }`}
                      >
                        <div>
                          <div className="font-semibold text-sm text-slate-900 dark:text-slate-100">
                            {c.type} &bull; {c.powerKw} kW
                          </div>
                          <div className="text-xs text-slate-500 dark:text-slate-400">
                            ₹{c.pricePerKwh}/kWh &bull; {c.availableCount}/{c.totalCount} free
                          </div>
                        </div>
                        <Zap
                          className={`w-4 h-4 ${
                            isSelected ? 'text-[#059669] dark:text-[#10B981]' : 'text-slate-400'
                          }`}
                        />
                      </button>
                    );
                  })}
                </div>
              </div>

              {/* Date & Duration */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label className="text-[11px] font-semibold text-slate-500 dark:text-slate-400 uppercase tracking-wider block mb-2">
                    2. Date
                  </label>
                  <div className="flex items-center gap-2">
                    <button
                      type="button"
                      onClick={() => setBookingDate(todayStr)}
                      className={`px-3 py-2 rounded-xl text-xs font-semibold border cursor-pointer ${
                        bookingDate === todayStr
                          ? 'bg-slate-900 dark:bg-[#10B981] text-white border-slate-900 dark:border-[#10B981]'
                          : 'bg-slate-50 dark:bg-[#0B1220] text-slate-700 dark:text-slate-300 border-slate-200 dark:border-slate-700'
                      }`}
                    >
                      Today
                    </button>
                    <button
                      type="button"
                      onClick={() => setBookingDate(tomorrowStr)}
                      className={`px-3 py-2 rounded-xl text-xs font-semibold border cursor-pointer ${
                        bookingDate === tomorrowStr
                          ? 'bg-slate-900 dark:bg-[#10B981] text-white border-slate-900 dark:border-[#10B981]'
                          : 'bg-slate-50 dark:bg-[#0B1220] text-slate-700 dark:text-slate-300 border-slate-200 dark:border-slate-700'
                      }`}
                    >
                      Tomorrow
                    </button>
                    <input
                      type="date"
                      min={todayStr}
                      value={bookingDate}
                      onChange={(e) => setBookingDate(e.target.value)}
                      className="flex-1 min-w-0 bg-slate-50 dark:bg-[#0B1220] border border-slate-200 dark:border-slate-700 rounded-xl px-2.5 py-1.5 text-xs text-slate-900 dark:text-slate-100 focus:outline-none focus:border-[#059669]"
                    />
                  </div>
                </div>

                <div>
                  <label className="text-[11px] font-semibold text-slate-500 dark:text-slate-400 uppercase tracking-wider block mb-2">
                    3. Duration
                  </label>
                  <div className="grid grid-cols-4 gap-1.5">
                    {[30, 60, 90, 120].map((mins) => (
                      <button
                        key={mins}
                        type="button"
                        onClick={() => setDurationMins(mins)}
                        className={`py-2 rounded-xl text-xs font-semibold border cursor-pointer ${
                          durationMins === mins
                            ? 'bg-cyan-50 dark:bg-cyan-500/15 border-[#06B6D4] text-cyan-700 dark:text-cyan-300'
                            : 'bg-slate-50 dark:bg-[#0B1220] border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300'
                        }`}
                      >
                        {mins}m
                      </button>
                    ))}
                  </div>
                </div>
              </div>

              {/* Time Slots */}
              <div>
                <div className="flex items-center justify-between mb-2">
                  <label className="text-[11px] font-semibold text-slate-500 dark:text-slate-400 uppercase tracking-wider flex items-center gap-1.5">
                    <Clock className="w-3.5 h-3.5 text-[#059669] dark:text-[#10B981]" />
                    <span>4. Time Slot</span>
                  </label>
                  <span className="text-[11px] text-[#059669] dark:text-[#10B981] font-semibold">
                    Solar &amp; Night slots save up to 15%
                  </span>
                </div>

                {loadingSlots ? (
                  <div className="grid grid-cols-2 sm:grid-cols-3 gap-2">
                    {Array.from({ length: 6 }).map((_, idx) => (
                      <div key={idx} className="h-14 rounded-xl skeleton-shimmer" />
                    ))}
                  </div>
                ) : (
                  <div className="grid grid-cols-2 sm:grid-cols-3 gap-2 max-h-56 overflow-y-auto pr-1">
                    {slots.map((slot) => {
                      const isFull = slot.availableBays <= 0 || slot.isBookedByYou;
                      const isSelected = selectedTimeSlot === slot.timeSlot;
                      return (
                        <button
                          key={slot.timeSlot}
                          type="button"
                          disabled={isFull}
                          onClick={() => setSelectedTimeSlot(slot.timeSlot)}
                          className={`p-2.5 rounded-xl border text-left transition-all ${
                            isFull
                              ? 'bg-slate-100 dark:bg-slate-800/50 border-slate-200 dark:border-slate-800 text-slate-400 cursor-not-allowed opacity-70'
                              : isSelected
                              ? 'bg-[#059669] border-[#059669] text-white shadow-sm cursor-pointer'
                              : 'bg-white dark:bg-[#0B1220] border-slate-200 dark:border-slate-700 hover:border-emerald-400 text-slate-800 dark:text-slate-100 cursor-pointer'
                          }`}
                        >
                          <div className="text-xs font-semibold">{slot.timeSlot}</div>
                          <div className="flex items-center justify-between mt-1 text-[10px]">
                            <span className={isSelected ? 'text-emerald-100' : 'text-slate-500 dark:text-slate-400'}>
                              {slot.isBookedByYou
                                ? 'Booked'
                                : slot.availableBays === 0
                                ? 'Full'
                                : `${slot.availableBays}/${slot.totalBays} free`}
                            </span>
                            {slot.discountPct > 0 && !isFull && (
                              <span
                                className={`px-1.5 py-0.5 rounded font-bold ${
                                  isSelected
                                    ? 'bg-white/20 text-white'
                                    : 'bg-emerald-50 dark:bg-emerald-500/15 text-[#059669] dark:text-[#10B981]'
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

              {/* Vehicle & Summary */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 p-4 rounded-2xl bg-slate-50 dark:bg-[#0B1220] border border-slate-200 dark:border-slate-800 items-center">
                <div>
                  <label className="text-[10px] font-semibold text-slate-500 dark:text-slate-400 uppercase flex items-center gap-1 mb-1">
                    <Car className="w-3.5 h-3.5 text-[#06B6D4]" /> Vehicle Reg. No
                  </label>
                  <input
                    type="text"
                    value={vehicleNumber}
                    onChange={(e) => setVehicleNumber(e.target.value.toUpperCase())}
                    placeholder="KA-01-EV-2026"
                    className="w-full bg-white dark:bg-[#151F30] border border-slate-200 dark:border-slate-700 rounded-xl px-3 py-2 text-xs font-semibold text-slate-900 dark:text-slate-100 focus:outline-none focus:border-[#059669]"
                  />
                </div>

                <div className="text-left sm:text-right space-y-0.5">
                  <div className="text-[10px] font-semibold text-slate-400 uppercase">Estimated Cost</div>
                  <div className="text-xl font-bold text-slate-900 dark:text-slate-50">
                    ₹{estCost.toLocaleString('en-IN')}{' '}
                    <span className="text-xs font-normal text-slate-500 dark:text-slate-400">
                      (~{estKwh} kWh @ ₹{effectiveRate}/kWh)
                    </span>
                  </div>
                  <div className="text-[10px] text-[#059669] dark:text-[#10B981] font-semibold flex items-center sm:justify-end gap-1">
                    <ShieldCheck className="w-3 h-3" /> Free cancellation anytime
                  </div>
                </div>
              </div>

              <button
                type="submit"
                disabled={submitting || !selectedTimeSlot}
                className="w-full py-3.5 rounded-2xl bg-gradient-to-r from-[#059669] to-[#06B6D4] text-white font-semibold text-sm shadow-lg shadow-emerald-600/20 hover:opacity-95 active:scale-[0.99] transition-all flex items-center justify-center gap-2 cursor-pointer disabled:opacity-50"
              >
                <Sparkles className="w-4 h-4" />
                <span>
                  {submitting
                    ? 'Reserving Charging Bay...'
                    : `Confirm Booking${selectedTimeSlot ? ` • ${selectedTimeSlot}` : ''}`}
                </span>
              </button>
            </form>
          )}
        </div>
      </div>
    </div>
  );
};
