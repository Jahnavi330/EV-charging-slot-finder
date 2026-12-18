import React, { useEffect, useRef, useState } from 'react';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';
import { Station, SupportedCity } from '../../types';
import {
  Navigation,
  CalendarCheck,
  LocateFixed,
  RefreshCw,
  Eye,
  Zap,
  Star
} from 'lucide-react';
import { getGoogleMapsDirUrl } from '../../utils/navigation';
import { useTheme } from '../../context/ThemeContext';

type MapMode = 'map' | 'satellite';

const MAPBOX_TOKEN = (import.meta.env.VITE_MAPBOX_ACCESS_TOKEN || '').trim();

function createCartoFallbackLayer(isDark: boolean): L.TileLayer {
  const style = isDark ? 'dark_all' : 'voyager';
  return L.tileLayer(`https://{s}.basemaps.cartocdn.com/${style}/{z}/{x}/{y}{r}.png`, {
    attribution: '&copy; <a href="https://carto.com/">CARTO</a> | ChargeIndia',
    maxZoom: 19,
    subdomains: 'abcd'
  });
}

function createMapboxLayer(mode: MapMode, isDark: boolean, token: string): L.TileLayer {
  const styleId =
    mode === 'satellite' ? 'satellite-streets-v12' : isDark ? 'dark-v11' : 'streets-v12';
  return L.tileLayer(
    `https://api.mapbox.com/styles/v1/mapbox/${styleId}/tiles/512/{z}/{x}/{y}@2x?access_token=${encodeURIComponent(
      token
    )}`,
    {
      attribution:
        '&copy; <a href="https://www.mapbox.com/about/maps/">Mapbox</a> &copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',
      tileSize: 512,
      zoomOffset: -1,
      maxZoom: 20
    }
  );
}

function getStatusMeta(state: Station['status']['state']) {
  switch (state) {
    case 'FREE':
      return { color: '#16A34A', ripple: 'pin-ripple-green', label: 'Available' };
    case 'OCCUPIED':
      return { color: '#0EA5E9', ripple: 'pin-ripple-cyan', label: 'In Use' };
    case 'QUEUE':
    case 'SLOW':
      return { color: '#F59E0B', ripple: 'pin-ripple-amber', label: state === 'QUEUE' ? 'Queue' : 'Slow' };
    default:
      return { color: '#F43F5E', ripple: 'pin-ripple-red', label: state === 'ICED' ? 'ICEd' : 'Offline' };
  }
}

interface EVMapProps {
  stations: Station[];
  selectedStation: Station | null;
  onSelectStation: (station: Station) => void;
  onViewDetails?: (station: Station) => void;
  onBookSlot?: (station: Station) => void;
  selectedCity: SupportedCity | null;
  userLocation: { lat: number; lng: number } | null;
}

export const EVMap: React.FC<EVMapProps> = ({
  stations,
  selectedStation,
  onSelectStation,
  onViewDetails,
  onBookSlot,
  selectedCity,
  userLocation
}) => {
  const { isDark } = useTheme();
  const mapContainerRef = useRef<HTMLDivElement>(null);
  const mapInstanceRef = useRef<L.Map | null>(null);
  const tileLayerRef = useRef<L.TileLayer | null>(null);
  const markersLayerRef = useRef<L.LayerGroup | null>(null);
  const onSelectRef = useRef(onSelectStation);
  onSelectRef.current = onSelectStation;

  const [mapMode, setMapMode] = useState<MapMode>('map');
  const [zoomLevel, setZoomLevel] = useState(12);
  const [usingFallbackTiles, setUsingFallbackTiles] = useState(!MAPBOX_TOKEN);

  // Initialize Leaflet Map
  useEffect(() => {
    const container = mapContainerRef.current;
    if (!container) return;

    const map = L.map(container, {
      center: [12.9716, 77.5946],
      zoom: 12,
      zoomControl: false
    });

    L.control.zoom({ position: 'bottomright' }).addTo(map);
    map.on('zoomend', () => setZoomLevel(map.getZoom()));

    mapInstanceRef.current = map;
    markersLayerRef.current = L.layerGroup().addTo(map);

    const resizeTimer = window.setTimeout(() => {
      map.invalidateSize();
    }, 150);

    return () => {
      window.clearTimeout(resizeTimer);
      map.remove();
      mapInstanceRef.current = null;
      tileLayerRef.current = null;
      markersLayerRef.current = null;
    };
  }, []);

  // Swap base tile layer on Map/Satellite toggle or Dark Mode switch
  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map) return;

    if (tileLayerRef.current) {
      map.removeLayer(tileLayerRef.current);
      tileLayerRef.current = null;
    }

    if (!MAPBOX_TOKEN || usingFallbackTiles) {
      tileLayerRef.current = createCartoFallbackLayer(isDark).addTo(map);
      return;
    }

    const layer = createMapboxLayer(mapMode, isDark, MAPBOX_TOKEN);
    let errorCount = 0;
    let switched = false;

    const handleTileError = (e: L.TileErrorEvent) => {
      errorCount += 1;
      console.warn('Mapbox tile failed to load:', e?.tile?.src);
      if (!switched && errorCount >= 5) {
        switched = true;
        setUsingFallbackTiles(true);
      }
    };

    layer.on('tileerror', handleTileError);
    layer.addTo(map);
    tileLayerRef.current = layer;

    return () => {
      layer.off('tileerror', handleTileError);
    };
  }, [mapMode, isDark, usingFallbackTiles]);

  // Fly to selected city
  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map || !selectedCity) return;
    if (selectedCity.name === 'All India') {
      map.flyTo([22.5, 79.0], 5, { duration: 1.0 });
    } else if (selectedCity.name === 'Expressways') {
      map.flyTo([19.5, 76.5], 6, { duration: 1.0 });
    } else {
      map.flyTo([selectedCity.lat, selectedCity.lng], 11, { duration: 1.0 });
    }
  }, [selectedCity]);

  // Fly to selected station
  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map || !selectedStation) return;
    const [lng, lat] = selectedStation.location.coordinates;
    map.flyTo([lat, lng], Math.max(map.getZoom(), 14), { duration: 0.9 });
  }, [selectedStation]);

  // Render Clustered & Status-Colored Markers
  useEffect(() => {
    const map = mapInstanceRef.current;
    const layer = markersLayerRef.current;
    if (!map || !layer) return;

    layer.clearLayers();

    const shouldCluster = zoomLevel < 13 && stations.length > 10;
    const CELL_PX = 62;

    if (shouldCluster) {
      const buckets = new Map<string, Station[]>();
      for (const st of stations) {
        const [lng, lat] = st.location.coordinates;
        const pt = map.latLngToContainerPoint([lat, lng]);
        const key = `${Math.floor(pt.x / CELL_PX)}:${Math.floor(pt.y / CELL_PX)}`;
        const arr = buckets.get(key);
        if (arr) arr.push(st);
        else buckets.set(key, [st]);
      }

      buckets.forEach((group) => {
        if (group.length === 1) {
          addStationMarker(group[0], layer);
          return;
        }
        const avgLat = group.reduce((sum, s) => sum + s.location.coordinates[1], 0) / group.length;
        const avgLng = group.reduce((sum, s) => sum + s.location.coordinates[0], 0) / group.length;
        const freeCount = group.filter((s) => s.status.state === 'FREE').length;

        const size = group.length >= 25 ? 46 : group.length >= 10 ? 40 : 36;
        const clusterIcon = L.divIcon({
          className: 'custom-station-pin',
          html: `
            <div
              style="width:${size}px;height:${size}px;background:linear-gradient(135deg,#059669,#06B6D4);box-shadow:0 8px 20px -6px rgba(5,150,105,0.55),0 0 0 4px rgba(5,150,105,0.18);"
              class="rounded-full flex flex-col items-center justify-center text-white font-bold cursor-pointer transition-transform hover:scale-110"
            >
              <span class="text-xs leading-none">${group.length}</span>
              ${freeCount > 0 ? `<span class="text-[8px] opacity-90 leading-tight">${freeCount} free</span>` : ''}
            </div>
          `,
          iconSize: [size, size],
          iconAnchor: [size / 2, size / 2]
        });

        const clusterMarker = L.marker([avgLat, avgLng], { icon: clusterIcon });
        clusterMarker.on('click', () => {
          map.flyTo([avgLat, avgLng], Math.min(16, zoomLevel + 2), { duration: 0.7 });
        });
        layer.addLayer(clusterMarker);
      });
    } else {
      stations.forEach((st) => addStationMarker(st, layer));
    }

    function addStationMarker(st: Station, target: L.LayerGroup) {
      const [lng, lat] = st.location.coordinates;
      const meta = getStatusMeta(st.status.state);
      const isFresh = st.status.freshnessLabel === 'Fresh';
      const maxPower = Math.max(...st.connectors.map((c) => c.powerKw), 30);
      const isSelected = selectedStation?.id === st.id;

      const pinBg = isDark ? '#151F30' : '#FFFFFF';
      const icon = L.divIcon({
        className: 'custom-station-pin',
        html: `
          <div class="relative flex flex-col items-center cursor-pointer group">
            ${isFresh ? `<div class="${meta.ripple}" style="top:0;"></div>` : ''}
            <div
              style="background:${pinBg};border:2.5px solid ${meta.color};box-shadow:0 8px 18px -6px rgba(15,23,42,0.32);"
              class="w-9 h-9 rounded-full flex items-center justify-center transition-transform duration-150 group-hover:scale-115 ${
                isSelected ? 'scale-120 ring-4 ring-emerald-400/45' : ''
              }"
            >
              <svg width="16" height="16" viewBox="0 0 24 24" fill="${meta.color}" stroke="${meta.color}" stroke-width="1.5" stroke-linejoin="round">
                <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon>
              </svg>
            </div>
            <div style="background:#0F172A;color:#FFFFFF;" class="-mt-1.5 px-1.5 py-0.5 rounded-full text-[9px] font-semibold shadow whitespace-nowrap">
              ${maxPower}kW
            </div>
          </div>
        `,
        iconSize: [40, 44],
        iconAnchor: [20, 22]
      });

      const marker = L.marker([lat, lng], { icon, zIndexOffset: isSelected ? 500 : 0 });
      marker.on('click', () => onSelectRef.current(st));
      target.addLayer(marker);
    }

    // User GPS Marker
    if (userLocation) {
      const userIcon = L.divIcon({
        className: 'custom-station-pin',
        html: `
          <div class="relative flex items-center justify-center">
            <div class="absolute w-9 h-9 rounded-full bg-cyan-400/35 animate-ping"></div>
            <div class="w-4 h-4 rounded-full bg-[#06B6D4] border-2 border-white shadow-md"></div>
          </div>
        `,
        iconSize: [36, 36],
        iconAnchor: [18, 18]
      });
      layer.addLayer(L.marker([userLocation.lat, userLocation.lng], { icon: userIcon, zIndexOffset: 600 }));
    }
  }, [stations, selectedStation, userLocation, zoomLevel, isDark]);

  const handleLocateMe = () => {
    const map = mapInstanceRef.current;
    if (!map) return;
    if (userLocation) {
      map.flyTo([userLocation.lat, userLocation.lng], 14, { duration: 1.0 });
    } else if (navigator.geolocation) {
      navigator.geolocation.getCurrentPosition(
        (pos) => map.flyTo([pos.coords.latitude, pos.coords.longitude], 14, { duration: 1.0 }),
        (err) => console.warn('GPS unavailable:', err.message)
      );
    }
  };

  const selectedMeta = selectedStation ? getStatusMeta(selectedStation.status.state) : null;
  const selectedMaxPower = selectedStation
    ? Math.max(...selectedStation.connectors.map((c) => c.powerKw), 30)
    : 0;
  const selectedAvail = selectedStation
    ? selectedStation.connectors.reduce((s, c) => s + (c.availableCount || 0), 0)
    : 0;
  const selectedTotal = selectedStation
    ? selectedStation.connectors.reduce((s, c) => s + (c.totalCount || 1), 0)
    : 0;
  const selectedMinPrice = selectedStation
    ? Math.min(...selectedStation.connectors.map((c) => c.pricePerKwh || 18))
    : 18;

  return (
    <div className="relative w-full h-full rounded-2xl overflow-hidden border border-[#E2E8F0] dark:border-slate-800 shadow-sm bg-slate-100 dark:bg-[#0B1220]">
      <div ref={mapContainerRef} className="w-full h-full min-h-[420px] z-0" />

      {/* Top-Left Legend */}
      <div className="absolute top-3.5 left-3.5 z-10 bg-white/92 dark:bg-[#151F30]/92 backdrop-blur-md px-3 py-1.5 rounded-full border border-slate-200 dark:border-slate-700/80 flex items-center gap-3 text-[11px] font-medium text-slate-700 dark:text-slate-200 shadow-sm">
        <span className="inline-flex items-center gap-1.5">
          <span className="w-2 h-2 rounded-full bg-[#16A34A]" /> Available
        </span>
        <span className="inline-flex items-center gap-1.5">
          <span className="w-2 h-2 rounded-full bg-[#0EA5E9]" /> In Use
        </span>
        <span className="inline-flex items-center gap-1.5">
          <span className="w-2 h-2 rounded-full bg-[#F59E0B]" /> Queue
        </span>
        <span className="inline-flex items-center gap-1.5">
          <span className="w-2 h-2 rounded-full bg-[#F43F5E]" /> Offline
        </span>
      </div>

      {/* Top-Right Map / Satellite Toggle */}
      <div className="absolute top-3.5 right-3.5 z-10 flex items-center gap-1.5">
        {MAPBOX_TOKEN && usingFallbackTiles && (
          <button
            type="button"
            onClick={() => setUsingFallbackTiles(false)}
            className="bg-amber-50 dark:bg-amber-500/20 hover:bg-amber-100 px-2.5 py-1.5 rounded-full border border-amber-300 dark:border-amber-500/40 text-amber-800 dark:text-amber-300 text-[11px] font-semibold flex items-center gap-1 shadow-sm cursor-pointer"
          >
            <RefreshCw className="w-3 h-3" />
            <span>Retry Mapbox</span>
          </button>
        )}

        <div className="bg-white/92 dark:bg-[#151F30]/92 backdrop-blur-md p-1 rounded-full border border-slate-200 dark:border-slate-700/80 flex items-center gap-0.5 text-[11px] font-semibold shadow-sm">
          <button
            type="button"
            onClick={() => setMapMode('map')}
            className={`px-3 py-1 rounded-full transition-all cursor-pointer ${
              mapMode === 'map'
                ? 'bg-slate-900 dark:bg-[#10B981] text-white'
                : 'text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white'
            }`}
          >
            Map
          </button>
          <button
            type="button"
            onClick={() => setMapMode('satellite')}
            disabled={!MAPBOX_TOKEN || usingFallbackTiles}
            title={!MAPBOX_TOKEN || usingFallbackTiles ? 'Requires Mapbox token' : 'Satellite view'}
            className={`px-3 py-1 rounded-full transition-all ${
              mapMode === 'satellite'
                ? 'bg-slate-900 dark:bg-[#10B981] text-white cursor-pointer'
                : !MAPBOX_TOKEN || usingFallbackTiles
                ? 'text-slate-400 cursor-not-allowed'
                : 'text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white cursor-pointer'
            }`}
          >
            Satellite
          </button>
        </div>
      </div>

      {/* Selected Station Popup Card */}
      {selectedStation && selectedMeta && (
        <div className="absolute bottom-4 left-4 right-16 sm:right-auto sm:w-[360px] z-10 bg-white/96 dark:bg-[#151F30]/96 backdrop-blur-xl border border-slate-200 dark:border-slate-700/80 rounded-2xl p-3.5 shadow-xl shadow-slate-900/15 dark:shadow-black/50 space-y-3 modal-enter">
          <div className="flex items-start justify-between gap-2">
            <div className="min-w-0">
              <div className="flex items-center gap-1.5 mb-1">
                <span className="text-[10px] font-semibold px-2 py-0.5 rounded-full bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300">
                  {selectedStation.operator}
                </span>
                <span
                  style={{ color: selectedMeta.color, borderColor: `${selectedMeta.color}40`, backgroundColor: `${selectedMeta.color}14` }}
                  className="text-[10px] font-semibold px-2 py-0.5 rounded-full border inline-flex items-center gap-1"
                >
                  <span style={{ backgroundColor: selectedMeta.color }} className="w-1.5 h-1.5 rounded-full" />
                  {selectedMeta.label}
                </span>
              </div>
              <div className="text-sm font-bold text-slate-900 dark:text-slate-50 truncate">
                {selectedStation.name}
              </div>
              <div className="flex items-center gap-2.5 mt-1 text-[11px] text-slate-500 dark:text-slate-400">
                <span className="inline-flex items-center gap-1 font-semibold text-slate-700 dark:text-slate-200">
                  <Zap className="w-3 h-3 text-[#059669]" /> {selectedMaxPower} kW
                </span>
                <span>{selectedAvail}/{selectedTotal} free</span>
                <span>₹{selectedMinPrice}/kWh</span>
                <span className="inline-flex items-center gap-0.5 font-semibold text-amber-600 dark:text-amber-400">
                  <Star className="w-3 h-3 fill-amber-400 text-amber-400" />
                  {selectedStation.rating.toFixed(1)}
                </span>
              </div>
            </div>
          </div>

          <div className="grid grid-cols-3 gap-1.5">
            {onBookSlot && (
              <button
                type="button"
                onClick={() => onBookSlot(selectedStation)}
                className="py-2 rounded-xl bg-gradient-to-r from-[#059669] to-[#06B6D4] text-white text-[11px] font-semibold flex items-center justify-center gap-1 shadow-sm hover:opacity-95 cursor-pointer"
              >
                <CalendarCheck className="w-3.5 h-3.5" />
                <span>Book</span>
              </button>
            )}
            <a
              href={getGoogleMapsDirUrl(
                selectedStation.location.coordinates[1],
                selectedStation.location.coordinates[0],
                userLocation
              )}
              target="_blank"
              rel="noopener noreferrer"
              className="py-2 rounded-xl bg-slate-100 dark:bg-slate-800 hover:bg-sky-50 dark:hover:bg-sky-500/20 text-slate-700 dark:text-slate-200 hover:text-[#0EA5E9] text-[11px] font-semibold flex items-center justify-center gap-1 transition-colors"
            >
              <Navigation className="w-3.5 h-3.5" />
              <span>Directions</span>
            </a>
            {onViewDetails && (
              <button
                type="button"
                onClick={() => onViewDetails(selectedStation)}
                className="py-2 rounded-xl bg-slate-100 dark:bg-slate-800 hover:bg-slate-200 dark:hover:bg-slate-700 text-slate-700 dark:text-slate-200 text-[11px] font-semibold flex items-center justify-center gap-1 transition-colors cursor-pointer"
              >
                <Eye className="w-3.5 h-3.5" />
                <span>Details</span>
              </button>
            )}
          </div>
        </div>
      )}

      {/* GPS Recenter Button */}
      <button
        type="button"
        onClick={handleLocateMe}
        title="Center on my location"
        aria-label="Center map on my GPS location"
        className="absolute bottom-24 right-2.5 z-10 w-[34px] h-[34px] rounded-xl bg-white/95 dark:bg-[#151F30]/95 border border-slate-200 dark:border-slate-700 text-[#059669] dark:text-[#10B981] hover:bg-[#059669] hover:text-white shadow-md flex items-center justify-center transition-colors cursor-pointer"
      >
        <LocateFixed className="w-4 h-4" />
      </button>
    </div>
  );
};
