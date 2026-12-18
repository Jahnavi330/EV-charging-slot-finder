import React, { useState, useEffect } from 'react';
import { Shield, Check, X, AlertTriangle, Activity, Users, MapPin, Zap, TrendingUp, BarChart3 } from 'lucide-react';
import { adminApi } from '../../services/api';

export const AdminDashboard: React.FC = () => {
  const [pendingStations, setPendingStations] = useState<any[]>([]);
  const [flaggedReviews, setFlaggedReviews] = useState<any[]>([]);
  const [analytics, setAnalytics] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [actionMsg, setActionMsg] = useState('');

  const loadData = async () => {
    setLoading(true);
    try {
      const [pending, flagged, stats] = await Promise.all([
        adminApi.getPendingStations(),
        adminApi.getFlaggedReviews(),
        adminApi.getAnalytics()
      ]);
      setPendingStations(pending);
      setFlaggedReviews(flagged);
      setAnalytics(stats);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadData();
  }, []);

  const handleApproveStation = async (id: string) => {
    try {
      await adminApi.approveStation(id);
      setActionMsg(`Station ${id} approved and published to live map!`);
      loadData();
      setTimeout(() => setActionMsg(''), 3000);
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8 animate-in fade-in">
      
      {/* Header */}
      <div className="border-b border-slate-200 pb-6 flex items-center justify-between">
        <div>
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-rose-50 border border-rose-200 text-rose-700 text-xs font-mono font-semibold mb-2">
            <Shield className="w-3.5 h-3.5" />
            <span>OPERATIONS &amp; MODERATION CONTROL</span>
          </div>
          <h2 className="text-3xl font-black font-display text-slate-900">
            Admin <span className="text-transparent bg-clip-text bg-gradient-to-r from-rose-600 via-amber-600 to-emerald-600">Operations Dashboard</span>
          </h2>
          <p className="text-sm text-slate-600 mt-1">
            Manage crowdsourced station approvals, inspect ML-flagged reviews, and monitor live EV charging network uptime.
          </p>
        </div>
      </div>

      {actionMsg && (
        <div className="p-4 rounded-2xl bg-emerald-50 border border-emerald-200 text-emerald-700 text-sm flex items-center gap-2">
          <Check className="w-4 h-4" />
          <span>{actionMsg}</span>
        </div>
      )}

      {/* Analytics KPI Overview */}
      {analytics && (
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          <div className="glass-card p-5 rounded-2xl">
            <span className="text-xs font-mono text-slate-500">TOTAL NETWORK STATIONS</span>
            <div className="text-3xl font-black font-display text-slate-900 mt-1">{analytics.metrics.totalStations}</div>
            <span className="text-[10px] text-emerald-700 font-mono font-semibold">+18 added this week</span>
          </div>

          <div className="glass-card p-5 rounded-2xl">
            <span className="text-xs font-mono text-slate-500">ACTIVE DAU DRIVERS</span>
            <div className="text-3xl font-black font-display text-sky-600 mt-1">{analytics.metrics.activeDau}</div>
            <span className="text-[10px] text-slate-500 font-mono">Live Sessions</span>
          </div>

          <div className="glass-card p-5 rounded-2xl">
            <span className="text-xs font-mono text-slate-500">NETWORK UPTIME ACCURACY</span>
            <div className="text-3xl font-black font-display text-emerald-600 mt-1">{analytics.metrics.networkHealthUptimePct}%</div>
            <span className="text-[10px] text-emerald-700 font-mono font-semibold">Verified Working</span>
          </div>

          <div className="glass-card p-5 rounded-2xl">
            <span className="text-xs font-mono text-slate-500">LIVE CHECK-INS TODAY</span>
            <div className="text-3xl font-black font-display text-amber-600 mt-1">{analytics.metrics.liveCheckinsToday}</div>
            <span className="text-[10px] text-slate-500 font-mono">Waze Crowd Reports</span>
          </div>
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        {/* Left: Pending Crowdsourced Stations */}
        <div className="lg:col-span-6 space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="font-bold text-base text-slate-900 flex items-center gap-2">
              <MapPin className="w-4 h-4 text-emerald-600" /> Crowdsourced Stations Pending Review ({pendingStations.length})
            </h3>
          </div>

          {pendingStations.length === 0 ? (
            <div className="p-8 rounded-3xl bg-white border border-slate-200 text-center text-slate-500 text-xs font-mono shadow-sm">
              ✅ All crowdsourced stations are moderated and published.
            </div>
          ) : (
            <div className="space-y-3">
              {pendingStations.map((st) => (
                <div key={st.id} className="glass-card p-5 rounded-2xl space-y-3">
                  <div className="flex items-start justify-between">
                    <div>
                      <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-slate-100 border border-slate-200 text-slate-700">
                        {st.operator}
                      </span>
                      <h4 className="font-bold text-slate-900 text-base mt-1">{st.name}</h4>
                      <p className="text-xs text-slate-500">{st.address}, {st.city}</p>
                    </div>

                    <div className="flex gap-2">
                      <button
                        onClick={() => handleApproveStation(st.id)}
                        className="px-3 py-1.5 rounded-xl bg-emerald-600 text-white font-bold text-xs flex items-center gap-1 hover:bg-emerald-700 transition-all cursor-pointer"
                      >
                        <Check className="w-3.5 h-3.5" />
                        <span>Approve</span>
                      </button>
                    </div>
                  </div>

                  <div className="text-[11px] text-slate-500 font-mono flex items-center justify-between pt-2 border-t border-slate-100">
                    <span>Submitted by: {st.status?.reportedBy || 'Driver'}</span>
                    <span>{st.connectors?.length || 1} Connectors</span>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Right: Flagged Reviews & Congested Hubs */}
        <div className="lg:col-span-6 space-y-6">
          <div className="space-y-4">
            <h3 className="font-bold text-base text-slate-900 flex items-center gap-2">
              <AlertTriangle className="w-4 h-4 text-amber-500" /> ML Trust &amp; Safety Flagged Reviews ({flaggedReviews.length})
            </h3>

            {flaggedReviews.length === 0 ? (
              <div className="p-6 rounded-3xl bg-white border border-slate-200 text-center text-slate-500 text-xs font-mono shadow-sm">
                🛡️ No suspicious or spam reviews detected.
              </div>
            ) : (
              <div className="space-y-3">
                {flaggedReviews.map((rev) => (
                  <div key={rev.id} className="p-4 rounded-2xl bg-rose-50 border border-rose-200 space-y-2">
                    <div className="flex items-center justify-between text-xs">
                      <span className="font-bold text-slate-900">{rev.userName}</span>
                      <span className="px-2 py-0.5 rounded bg-rose-100 text-rose-700 font-mono text-[10px]">
                        Fraud Score: {rev.fraudScore}
                      </span>
                    </div>
                    <p className="text-xs text-slate-700 italic">&ldquo;{rev.comment}&rdquo;</p>
                    <div className="text-[10px] text-rose-700 font-mono">
                      Reason: {rev.flagReason || 'Promotional pattern / suspicious spam'}
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>

          {analytics && (
            <div className="glass-panel p-5 rounded-3xl space-y-3">
              <h3 className="text-xs font-mono text-slate-500 uppercase tracking-wider flex items-center gap-2 font-semibold">
                <Activity className="w-4 h-4 text-sky-600" /> Most Congested Charging Hubs
              </h3>

              <div className="space-y-2.5">
                {analytics.mostCongestedHubs.map((hub: any, i: number) => (
                  <div key={i} className="p-3 rounded-xl bg-slate-50 border border-slate-200 flex items-center justify-between text-xs">
                    <div>
                      <span className="font-bold text-slate-900 block">{hub.name}</span>
                      <span className="text-[10px] text-slate-500 font-mono">{hub.queueFrequency}</span>
                    </div>
                    <div className="text-right font-mono">
                      <span className="text-amber-600 font-bold">{hub.avgWaitMins}m avg wait</span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>

    </div>
  );
};
