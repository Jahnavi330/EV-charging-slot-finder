import React, { useState, useEffect } from 'react';
import {
  X,
  Zap,
  MapPin,
  Clock,
  Phone,
  Star,
  ShieldCheck,
  Navigation,
  CheckCircle2,
  Activity,
  Coffee,
  Car,
  Send,
  Sparkles,
  CalendarCheck
} from 'lucide-react';
import { Station, Review } from '../../types';
import { reviewApi } from '../../services/api';
import { useAuth } from '../../context/AuthContext';
import { getGoogleMapsDirUrl } from '../../utils/navigation';

interface StationDrawerProps {
  station: Station | null;
  onClose: () => void;
  onOpenCheckin: (station: Station) => void;
  onBookSlot: (station: Station) => void;
  userLocation?: { lat: number; lng: number } | null;
}

export const StationDrawer: React.FC<StationDrawerProps> = ({
  station,
  onClose,
  onOpenCheckin,
  onBookSlot,
  userLocation
}) => {
  const { user } = useAuth();
  const [reviews, setReviews] = useState<Review[]>([]);
  const [newComment, setNewComment] = useState('');
  const [newRating, setNewRating] = useState(5);
  const [submittingReview, setSubmittingReview] = useState(false);
  const [reviewSuccessMsg, setReviewSuccessMsg] = useState('');

  useEffect(() => {
    if (station) {
      reviewApi.getReviews(station.id).then((data) => {
        setReviews(data);
      });
    }
  }, [station]);

  if (!station) return null;

  const handleAddReview = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!newComment.trim()) return;

    setSubmittingReview(true);
    try {
      const res = await reviewApi.submitReview({
        stationId: station.id,
        rating: newRating,
        comment: newComment,
        evModel: user?.evModel || 'Tata Nexon EV Max',
        connectorType: station.connectors[0]?.type || 'CCS2'
      });
      setReviewSuccessMsg(res.message || 'Review submitted! +30 XP earned.');
      setNewComment('');
      const updated = await reviewApi.getReviews(station.id);
      setReviews(updated);
      setTimeout(() => setReviewSuccessMsg(''), 4000);
    } catch (err) {
      console.error(err);
    } finally {
      setSubmittingReview(false);
    }
  };

  const statusColorMap = {
    FREE: { bg: 'bg-emerald-50', text: 'text-emerald-700', border: 'border-emerald-200', label: 'Working & Free' },
    OCCUPIED: { bg: 'bg-sky-50', text: 'text-sky-700', border: 'border-sky-200', label: 'Occupied / In Use' },
    QUEUE: { bg: 'bg-amber-50', text: 'text-amber-700', border: 'border-amber-200', label: `In Queue (${station.status.queueCount} Cars Waiting)` },
    SLOW: { bg: 'bg-amber-50', text: 'text-amber-700', border: 'border-amber-200', label: 'Slow / Reduced Power' },
    BROKEN: { bg: 'bg-rose-50', text: 'text-rose-700', border: 'border-rose-200', label: 'Out of Order / No Grid Power' },
    ICED: { bg: 'bg-rose-50', text: 'text-rose-700', border: 'border-rose-200', label: 'ICEd (Blocked by Petrol/Diesel Car)' }
  };

  const statusStyle = statusColorMap[station.status.state] || statusColorMap.FREE;
  const googleMapsUrl = getGoogleMapsDirUrl(
    station.location.coordinates[1],
    station.location.coordinates[0],
    userLocation
  );

  return (
    <div className="fixed inset-y-0 right-0 z-50 w-full max-w-lg bg-white/95 dark:bg-[#151F30]/98 backdrop-blur-2xl border-l border-slate-200 dark:border-slate-700/80 shadow-2xl flex flex-col overflow-hidden modal-enter">
      {/* Top Header */}
      <div className="p-5 border-b border-slate-200 dark:border-slate-800 flex items-start justify-between bg-slate-50/90 dark:bg-[#0B1220]/70">
        <div>
          <div className="flex items-center gap-2 mb-1 flex-wrap">
            <span className="px-2.5 py-0.5 rounded-full text-[11px] font-semibold bg-white dark:bg-slate-800 text-slate-700 dark:text-slate-200 border border-slate-200 dark:border-slate-700">
              {station.operator}
            </span>
            <div className="flex items-center text-amber-500 text-xs font-bold gap-1">
              <Star className="w-3.5 h-3.5 fill-amber-400 text-amber-400" />
              <span className="text-slate-900 dark:text-slate-100">{station.rating.toFixed(1)}</span>
              <span className="text-slate-500 dark:text-slate-400 font-normal">({station.reviewCount} reviews)</span>
            </div>
            {station.distanceKm !== undefined && (
              <span className="px-2 py-0.5 rounded-full text-[10px] font-semibold bg-sky-50 dark:bg-sky-500/15 text-sky-700 dark:text-sky-300 border border-sky-200 dark:border-sky-500/30">
                {station.distanceKm} km away
              </span>
            )}
          </div>
          <h2 className="text-xl font-bold text-slate-900 dark:text-slate-50 leading-snug">{station.name}</h2>

          <div className="flex items-center gap-2 mt-1.5 flex-wrap">
            {station.connectors.some((c) => ['CCS2', 'Type2', 'GB/T', 'Bharat DC-001'].includes(c.type)) && (
              <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-sky-50 text-sky-700 border border-sky-200 text-[10px] font-mono font-bold">
                🚗 4-Wheeler Ready
              </span>
            )}
            {station.connectors.some((c) => ['Ather Grid', '15A Socket', 'Type2', 'Bharat DC-001'].includes(c.type)) && (
              <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-emerald-50 text-emerald-700 border border-emerald-200 text-[10px] font-mono font-bold">
                🛵 2-Wheeler Ready
              </span>
            )}
            <span className="text-xs text-slate-600 flex items-center gap-1">
              <MapPin className="w-3.5 h-3.5 text-emerald-600 shrink-0" />
              <span>{station.address}</span>
            </span>
          </div>
        </div>

        <button
          onClick={onClose}
          className="p-2 rounded-xl bg-white hover:bg-slate-100 border border-slate-200 text-slate-500 hover:text-slate-900 transition-colors cursor-pointer"
        >
          <X className="w-5 h-5" />
        </button>
      </div>

      {/* Scrollable Content */}
      <div className="flex-1 overflow-y-auto p-5 space-y-6">
        {/* Live Status Banner */}
        <div className={`p-4 rounded-2xl border ${statusStyle.bg} ${statusStyle.border} space-y-2`}>
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2">
              <span className="w-2.5 h-2.5 rounded-full bg-current animate-ping" />
              <span className={`font-bold text-sm ${statusStyle.text}`}>{statusStyle.label}</span>
            </div>
            <div className="flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-white border border-slate-200 text-[11px] font-mono text-slate-700">
              <Activity className="w-3 h-3 text-emerald-600" />
              <span>Score: {station.status.freshnessScore}% ({station.status.freshnessLabel})</span>
            </div>
          </div>

          {station.status.note && (
            <p className="text-xs text-slate-700 italic bg-white/80 p-2.5 rounded-xl border border-slate-200/80">
              &ldquo;{station.status.note}&rdquo;
            </p>
          )}

          <div className="flex items-center justify-between text-[11px] text-slate-600 font-mono pt-1">
            <span>Reported by: <strong className="text-slate-900">{station.status.reportedBy || 'Driver Verified'}</strong></span>
            <span>Badge: <span className="text-emerald-700 font-semibold">{station.status.reportedByBadge || 'Charger Scout'}</span></span>
          </div>

          <button
            onClick={() => onOpenCheckin(station)}
            className="w-full mt-2 py-2.5 rounded-xl bg-gradient-to-r from-emerald-500 to-sky-500 text-white font-bold text-xs flex items-center justify-center gap-1.5 shadow-sm hover:scale-[1.01] active:scale-95 transition-all cursor-pointer"
          >
            <Zap className="w-3.5 h-3.5 fill-white" />
            <span>Update Live Status (+50 XP)</span>
          </button>
        </div>

        {/* Dynamic Cost Per KM & Monthly Savings Preview */}
        <div className="glass-card p-4 rounded-2xl border border-slate-200 space-y-3">
          <div className="flex items-center justify-between">
            <div className="text-xs font-mono text-slate-500 flex items-center gap-1.5">
              <Car className="w-4 h-4 text-sky-600" />
              <span>DYNAMIC RUNNING COST</span>
            </div>
            <span className="text-[11px] text-slate-500 font-mono">{user?.evModel || 'Tata Nexon EV Max'}</span>
          </div>

          <div className="flex items-baseline justify-between pt-1">
            <div>
              <span className="text-2xl font-black font-display text-slate-900">
                ₹{station.effectiveCostPerKm || 2.15}
              </span>
              <span className="text-xs text-slate-500 ml-1">/ km driving cost</span>
            </div>
            <div className="text-right text-xs text-slate-500 font-mono">
              ₹{Math.min(...station.connectors.map((c) => c.pricePerKwh || 18), 18)} / kWh tariff
            </div>
          </div>

          {(() => {
            const evCostKm = station.effectiveCostPerKm || 2.15;
            const petrolCostKm = 7.3;
            const monthlySave = Math.max(0, Math.round((petrolCostKm - evCostKm) * 1200));
            return (
              <div className="p-2.5 rounded-xl bg-emerald-50 border border-emerald-200 flex items-center justify-between text-xs font-mono">
                <span className="text-slate-700">Est. savings @ 1,200 km/mo:</span>
                <span className="text-emerald-700 font-bold">₹{monthlySave.toLocaleString('en-IN')}/mo vs Petrol</span>
              </div>
            );
          })()}
        </div>

        {/* Connectors & Availability */}
        <div>
          <h3 className="text-xs font-mono text-slate-500 mb-3 uppercase tracking-wider flex items-center gap-1.5">
            <Zap className="w-3.5 h-3.5 text-emerald-600" /> Available Connectors ({station.connectors.length})
          </h3>
          <div className="space-y-2.5">
            {station.connectors.map((c) => (
              <div
                key={c.id}
                className="p-3.5 rounded-xl bg-slate-50 border border-slate-200 flex items-center justify-between"
              >
                <div className="flex items-center gap-3">
                  <div className="w-11 h-11 rounded-xl bg-emerald-50 border border-emerald-200 flex items-center justify-center font-mono font-bold text-xs text-emerald-700">
                    {c.powerKw}kW
                  </div>
                  <div>
                    <div className="font-bold text-sm text-slate-900">{c.type}</div>
                    <div className="text-xs text-slate-500">
                      ₹{c.pricePerKwh} / kWh {c.flatParkingFee > 0 ? `+ ₹${c.flatParkingFee} parking` : ''}
                    </div>
                  </div>
                </div>

                <div className="text-right">
                  <span
                    className={`px-2.5 py-1 rounded-full text-xs font-mono font-bold ${
                      c.availableCount > 0
                        ? 'bg-emerald-50 text-emerald-700 border border-emerald-200'
                        : 'bg-rose-50 text-rose-700 border border-rose-200'
                    }`}
                  >
                    {c.availableCount} / {c.totalCount} Free
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Station Amenities */}
        <div>
          <h3 className="text-xs font-mono text-slate-500 mb-3 uppercase tracking-wider flex items-center gap-1.5">
            <Coffee className="w-3.5 h-3.5 text-sky-600" /> Station Amenities
          </h3>
          <div className="flex flex-wrap gap-2">
            {station.amenities.map((amenity, idx) => (
              <span
                key={idx}
                className="px-3 py-1.5 rounded-xl bg-slate-100 border border-slate-200 text-xs font-medium text-slate-700 flex items-center gap-1.5"
              >
                <CheckCircle2 className="w-3 h-3 text-emerald-600" />
                {amenity}
              </span>
            ))}
          </div>
        </div>

        {/* Operating Hours & Contact */}
        <div className="grid grid-cols-2 gap-3 text-xs">
          <div className="p-3 rounded-xl bg-slate-50 border border-slate-200 flex items-center gap-2.5">
            <Clock className="w-4 h-4 text-slate-500 shrink-0" />
            <div>
              <div className="text-slate-400 font-mono">HOURS</div>
              <div className="text-slate-800 font-semibold">{station.operatingHours}</div>
            </div>
          </div>
          <div className="p-3 rounded-xl bg-slate-50 border border-slate-200 flex items-center gap-2.5">
            <Phone className="w-4 h-4 text-slate-500 shrink-0" />
            <div>
              <div className="text-slate-400 font-mono">HELPLINE</div>
              <div className="text-slate-800 font-semibold">{station.contactPhone || '1800-209-8282'}</div>
            </div>
          </div>
        </div>

        {/* User Reviews Section */}
        <div>
          <div className="flex items-center justify-between mb-3">
            <h3 className="text-xs font-mono text-slate-500 uppercase tracking-wider flex items-center gap-1.5">
              <ShieldCheck className="w-3.5 h-3.5 text-emerald-600" /> Driver Reviews ({reviews.length})
            </h3>
            <span className="text-[10px] text-slate-400 font-mono">ML Verified</span>
          </div>

          <form onSubmit={handleAddReview} className="mb-4 p-3.5 rounded-2xl bg-slate-50 border border-slate-200 space-y-3">
            <div className="flex items-center justify-between">
              <span className="text-xs font-medium text-slate-700">Rate your experience:</span>
              <div className="flex gap-1">
                {[1, 2, 3, 4, 5].map((star) => (
                  <button
                    key={star}
                    type="button"
                    onClick={() => setNewRating(star)}
                    className="p-0.5 text-amber-400 focus:outline-none cursor-pointer"
                  >
                    <Star className={`w-4 h-4 ${star <= newRating ? 'fill-amber-400 text-amber-400' : 'text-slate-300'}`} />
                  </button>
                ))}
              </div>
            </div>

            <textarea
              value={newComment}
              onChange={(e) => setNewComment(e.target.value)}
              placeholder="How was the charging speed, amenities, or queue?"
              rows={2}
              className="w-full bg-white border border-slate-200 focus:border-emerald-500 rounded-xl p-2.5 text-xs text-slate-900 focus:outline-none"
            />

            {reviewSuccessMsg && (
              <div className="text-xs text-emerald-700 flex items-center gap-1 font-medium">
                <Sparkles className="w-3.5 h-3.5" />
                {reviewSuccessMsg}
              </div>
            )}

            <button
              type="submit"
              disabled={submittingReview || !newComment.trim()}
              className="w-full py-2 rounded-xl bg-slate-900 hover:bg-slate-800 text-xs font-semibold text-white transition-all disabled:opacity-40 flex items-center justify-center gap-1.5 cursor-pointer"
            >
              <Send className="w-3.5 h-3.5" />
              <span>Submit Review (+30 XP)</span>
            </button>
          </form>

          <div className="space-y-3">
            {reviews.map((rev) => (
              <div key={rev.id} className="p-3 rounded-xl bg-slate-50 border border-slate-200 space-y-1.5">
                <div className="flex items-center justify-between text-xs">
                  <div className="flex items-center gap-1.5">
                    <span className="font-bold text-slate-900">{rev.userName}</span>
                    <span className="px-1.5 py-0.5 rounded text-[10px] bg-white border border-slate-200 text-slate-600">{rev.userBadge}</span>
                  </div>
                  <div className="flex items-center text-amber-500">
                    <Star className="w-3 h-3 fill-amber-400 text-amber-400 mr-1" />
                    <span className="font-bold text-slate-800">{rev.rating}</span>
                  </div>
                </div>

                <p className="text-xs text-slate-700">{rev.comment}</p>

                <div className="flex items-center justify-between text-[10px] text-slate-500 font-mono">
                  <span>EV: {rev.evModel || 'Tata Nexon EV'}</span>
                  {rev.fraudScore < 0.3 && (
                    <span className="text-emerald-700 flex items-center gap-0.5 font-semibold">
                      <ShieldCheck className="w-3 h-3" /> Genuine Driver
                    </span>
                  )}
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Sticky Bottom Actions */}
      <div className="p-4 border-t border-slate-200 dark:border-slate-800 bg-white dark:bg-[#0B1220] flex flex-wrap items-center gap-2.5">
        <button
          onClick={() => onBookSlot(station)}
          className="flex-1 py-3 px-4 rounded-xl bg-gradient-to-r from-[#059669] to-[#06B6D4] text-white font-semibold text-sm flex items-center justify-center gap-2 shadow-md hover:opacity-95 active:scale-[0.98] transition-all cursor-pointer"
        >
          <CalendarCheck className="w-4 h-4" />
          <span>Book Slot</span>
        </button>

        <a
          href={googleMapsUrl}
          target="_blank"
          rel="noopener noreferrer"
          className="flex-1 py-3 px-4 rounded-xl bg-slate-100 dark:bg-slate-800 hover:bg-sky-600 text-slate-800 dark:text-slate-100 hover:text-white border border-slate-200 dark:border-slate-700 font-semibold text-sm flex items-center justify-center gap-2 transition-all cursor-pointer"
        >
          <Navigation className="w-4 h-4" />
          <span>Directions</span>
        </a>

        <button
          onClick={() => onOpenCheckin(station)}
          className="py-3 px-4 rounded-xl bg-slate-100 dark:bg-slate-800 hover:bg-slate-200 dark:hover:bg-slate-700 text-slate-800 dark:text-slate-100 border border-slate-200 dark:border-slate-700 font-semibold text-sm flex items-center justify-center gap-1.5 transition-all cursor-pointer"
          title="Update Live Status"
        >
          <Zap className="w-4 h-4 text-[#059669] dark:text-[#10B981]" />
          <span>Status</span>
        </button>
      </div>
    </div>
  );
};
