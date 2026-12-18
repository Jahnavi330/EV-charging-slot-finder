import React, { useState, useEffect } from 'react';
import { MessageSquare, Heart, Share2, PlusCircle, Sparkles, MapPin, Zap, Send, ShieldCheck } from 'lucide-react';
import { CommunityPost } from '../../types';
import { communityApi } from '../../services/api';
import { useAuth } from '../../context/AuthContext';

export const CommunityFeed: React.FC = () => {
  const { user, addXp } = useAuth();
  const [posts, setPosts] = useState<CommunityPost[]>([]);
  const [isCreating, setIsCreating] = useState(false);
  
  const [title, setTitle] = useState('');
  const [content, setContent] = useState('');
  const [routeTaken, setRouteTaken] = useState('');
  const [efficiencyWhKm, setEfficiencyWhKm] = useState<number | undefined>(138);
  const [submitting, setSubmitting] = useState(false);
  const [successMsg, setSuccessMsg] = useState('');

  useEffect(() => {
    communityApi.getFeed().then((data) => {
      if (data && data.length > 0) setPosts(data);
    });
  }, []);

  const handleCreatePost = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!title.trim() || !content.trim()) return;

    setSubmitting(true);
    try {
      const res = await communityApi.createPost({
        title,
        content,
        evModel: user?.evModel || 'Tata Nexon EV Max',
        routeTaken: routeTaken.trim() || undefined,
        efficiencyWhKm: efficiencyWhKm || 140,
        photos: [
          'https://images.unsplash.com/photo-1563720223185-11003d516935?auto=format&fit=crop&w=800&q=80'
        ],
        tags: ['RoadTrip', 'Community', 'EVIndia']
      });

      addXp(40);
      setSuccessMsg('Road trip post published! +40 XP earned.');
      setTitle('');
      setContent('');
      setRouteTaken('');
      setIsCreating(false);

      const updated = await communityApi.getFeed();
      setPosts(updated);
      setTimeout(() => setSuccessMsg(''), 4000);
    } catch (err) {
      console.error(err);
    } finally {
      setSubmitting(false);
    }
  };

  const handleLike = async (postId: string) => {
    try {
      await communityApi.likePost(postId);
      setPosts((prev) =>
        prev.map((p) => (p.id === postId ? { ...p, likesCount: p.likesCount + 1 } : p))
      );
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 py-8 space-y-8 animate-in fade-in">
      
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-slate-200 pb-6">
        <div>
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-sky-50 border border-sky-200 text-sky-700 text-xs font-mono font-semibold mb-2">
            <MessageSquare className="w-3.5 h-3.5" />
            <span>COMMUNITY ROAD TRIP EXPERIENCES</span>
          </div>
          <h2 className="text-3xl font-black font-display text-slate-900">
            EV Drivers <span className="text-transparent bg-clip-text bg-gradient-to-r from-sky-600 to-emerald-600">Community Feed</span>
          </h2>
          <p className="text-sm text-slate-600 mt-1">
            Real experiences, route efficiency stats, and charging hub tips from EV drivers across India.
          </p>
        </div>

        <button
          onClick={() => setIsCreating(!isCreating)}
          className="px-5 py-3 rounded-2xl bg-gradient-to-r from-emerald-500 to-sky-500 text-white font-bold text-sm shadow-md flex items-center justify-center gap-2 transition-all hover:scale-[1.02] active:scale-95 cursor-pointer"
        >
          <PlusCircle className="w-4 h-4" />
          <span>Post Road Trip (+40 XP)</span>
        </button>
      </div>

      {successMsg && (
        <div className="p-4 rounded-2xl bg-emerald-50 border border-emerald-200 text-emerald-700 text-sm flex items-center gap-2">
          <Sparkles className="w-4 h-4" />
          <span>{successMsg}</span>
        </div>
      )}

      {/* Create Post Card */}
      {isCreating && (
        <form onSubmit={handleCreatePost} className="glass-panel p-6 rounded-3xl border border-emerald-300 space-y-4 shadow-xl animate-in zoom-in-95">
          <h3 className="text-base font-bold text-slate-900 flex items-center gap-2">
            <Sparkles className="w-4 h-4 text-emerald-600" /> Share Your Highway EV Trip
          </h3>

          <div>
            <label className="text-xs font-mono text-slate-500 block mb-1">STORY TITLE</label>
            <input
              type="text"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              placeholder="e.g. Bangalore to Mysuru in Nexon EV Max with 28% buffer!"
              className="w-full bg-slate-50 border border-slate-200 focus:border-emerald-500 rounded-xl px-3.5 py-2.5 text-sm text-slate-900 focus:outline-none"
              required
            />
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
            <div>
              <label className="text-xs font-mono text-slate-500 block mb-1">HIGHWAY ROUTE TAKEN</label>
              <input
                type="text"
                value={routeTaken}
                onChange={(e) => setRouteTaken(e.target.value)}
                placeholder="e.g. Bengaluru-Mysuru Expressway (145 km)"
                className="w-full bg-slate-50 border border-slate-200 rounded-xl px-3.5 py-2 text-xs text-slate-900 focus:outline-none"
              />
            </div>
            <div>
              <label className="text-xs font-mono text-slate-500 block mb-1">AVERAGE EFFICIENCY (Wh/km)</label>
              <input
                type="number"
                value={efficiencyWhKm || ''}
                onChange={(e) => setEfficiencyWhKm(Number(e.target.value))}
                placeholder="e.g. 138"
                className="w-full bg-slate-50 border border-slate-200 rounded-xl px-3.5 py-2 text-xs text-slate-900 focus:outline-none"
              />
            </div>
          </div>

          <div>
            <label className="text-xs font-mono text-slate-500 block mb-1">TRIP DETAILS & CHARGING TIPS</label>
            <textarea
              rows={4}
              value={content}
              onChange={(e) => setContent(e.target.value)}
              placeholder="Describe your charging stops, queue conditions, AC settings, and driving speed..."
              className="w-full bg-slate-50 border border-slate-200 focus:border-emerald-500 rounded-xl p-3 text-xs text-slate-900 focus:outline-none"
              required
            />
          </div>

          <div className="flex justify-end gap-3 pt-2">
            <button
              type="button"
              onClick={() => setIsCreating(false)}
              className="px-4 py-2 rounded-xl text-xs text-slate-500 hover:text-slate-900 cursor-pointer"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={submitting}
              className="px-6 py-2.5 rounded-xl bg-emerald-600 text-white font-bold text-xs shadow-sm hover:bg-emerald-700 transition-all cursor-pointer"
            >
              {submitting ? 'Publishing...' : 'Publish Post (+40 XP)'}
            </button>
          </div>
        </form>
      )}

      {/* Feed List */}
      <div className="space-y-6">
        {posts.map((post) => (
          <article
            key={post.id}
            className="glass-card p-6 rounded-3xl space-y-4"
          >
            {/* Author Row */}
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-3">
                <div className="w-10 h-10 rounded-2xl bg-gradient-to-br from-sky-500 to-emerald-500 flex items-center justify-center font-bold text-white font-display">
                  {post.userName.charAt(0)}
                </div>
                <div>
                  <div className="flex items-center gap-2">
                    <span className="font-bold text-slate-900 text-sm">{post.userName}</span>
                    <span className="px-2 py-0.5 rounded-full text-[10px] font-mono bg-slate-100 border border-slate-200 text-slate-600">
                      {post.userBadge}
                    </span>
                  </div>
                  <div className="text-xs text-slate-500 font-mono">
                    EV: <strong className="text-slate-700">{post.evModel}</strong>
                  </div>
                </div>
              </div>

              {post.efficiencyWhKm && (
                <div className="text-right px-3 py-1.5 rounded-xl bg-emerald-50 border border-emerald-200 font-mono text-xs">
                  <span className="text-emerald-700 font-bold">{post.efficiencyWhKm} Wh/km</span>
                  <span className="text-[10px] text-slate-500 block">Efficiency</span>
                </div>
              )}
            </div>

            {/* Post Content */}
            <div className="space-y-2">
              <h3 className="text-lg font-bold text-slate-900">{post.title}</h3>
              <p className="text-sm text-slate-700 leading-relaxed">{post.content}</p>
            </div>

            {/* Tagged Route / Station Badge */}
            {(post.routeTaken || post.stationTaggedName) && (
              <div className="flex flex-wrap gap-2 text-xs font-mono">
                {post.routeTaken && (
                  <span className="px-3 py-1 rounded-xl bg-sky-50 text-sky-700 border border-sky-200 flex items-center gap-1.5">
                    <MapPin className="w-3.5 h-3.5" /> {post.routeTaken}
                  </span>
                )}
                {post.stationTaggedName && (
                  <span className="px-3 py-1 rounded-xl bg-emerald-50 text-emerald-700 border border-emerald-200 flex items-center gap-1.5">
                    <Zap className="w-3.5 h-3.5" /> {post.stationTaggedName}
                  </span>
                )}
              </div>
            )}

            {/* Photo Preview if any */}
            {post.photos && post.photos.length > 0 && (
              <div className="rounded-2xl overflow-hidden max-h-64 border border-slate-200">
                <img src={post.photos[0]} alt="Trip" className="w-full h-full object-cover" />
              </div>
            )}

            {/* Actions Bar */}
            <div className="flex items-center justify-between pt-2 border-t border-slate-100 text-xs text-slate-500">
              <div className="flex items-center gap-4">
                <button
                  onClick={() => handleLike(post.id)}
                  className="flex items-center gap-1.5 text-slate-600 hover:text-rose-600 transition-colors cursor-pointer"
                >
                  <Heart className="w-4 h-4 fill-rose-500/15 hover:fill-rose-500" />
                  <span>{post.likesCount} Helpful</span>
                </button>

                <div className="flex items-center gap-1.5 text-slate-500">
                  <MessageSquare className="w-4 h-4" />
                  <span>{post.commentsCount || post.comments.length} Comments</span>
                </div>
              </div>

              <div className="flex items-center gap-1 text-emerald-700 font-mono text-[11px] font-semibold">
                <ShieldCheck className="w-3.5 h-3.5" />
                <span>Verified Trip</span>
              </div>
            </div>
          </article>
        ))}
      </div>

    </div>
  );
};
