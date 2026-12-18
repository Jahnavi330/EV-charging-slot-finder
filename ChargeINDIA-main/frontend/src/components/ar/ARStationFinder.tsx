import React, { useState, useEffect, useRef } from 'react';
import { X, Compass, Navigation, Zap, Crosshair } from 'lucide-react';
import { Station } from '../../types';
import { getGoogleMapsDirUrl } from '../../utils/navigation';

interface ARStationFinderProps {
  isOpen: boolean;
  onClose: () => void;
  stations: Station[];
}

export const ARStationFinder: React.FC<ARStationFinderProps> = ({
  isOpen,
  onClose,
  stations
}) => {
  const videoRef = useRef<HTMLVideoElement>(null);
  const [cameraActive, setCameraActive] = useState(false);
  const [compassBearing, setCompassBearing] = useState(48);
  const [nearestStation, setNearestStation] = useState<Station | null>(null);

  useEffect(() => {
    if (stations.length > 0) {
      setNearestStation(stations[0]);
    }
  }, [stations]);

  // Start WebCam
  useEffect(() => {
    if (!isOpen) {
      if (videoRef.current && videoRef.current.srcObject) {
        const stream = videoRef.current.srcObject as MediaStream;
        stream.getTracks().forEach((track) => track.stop());
      }
      setCameraActive(false);
      return;
    }

    if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia) {
      navigator.mediaDevices
        .getUserMedia({ video: { facingMode: 'environment' } })
        .then((stream) => {
          if (videoRef.current) {
            videoRef.current.srcObject = stream;
            setCameraActive(true);
          }
        })
        .catch((err) => {
          console.warn('Camera access not granted or not available, using simulated AR HUD', err);
          setCameraActive(false);
        });
    }

    // Compass simulation loop
    const interval = setInterval(() => {
      setCompassBearing((prev) => (prev + 1) % 360);
    }, 150);

    return () => {
      clearInterval(interval);
    };
  }, [isOpen]);

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/90 backdrop-blur-lg p-2 sm:p-4 animate-in fade-in">
      <div className="relative w-full max-w-2xl h-[85vh] bg-[#0A0A0F] border border-white/20 rounded-3xl overflow-hidden flex flex-col shadow-2xl">
        
        {/* Camera Feed or Cyber Video Simulation */}
        <div className="relative flex-1 bg-black overflow-hidden flex items-center justify-center">
          {cameraActive ? (
            <video
              ref={videoRef}
              autoPlay
              playsInline
              muted
              className="w-full h-full object-cover"
            />
          ) : (
            <div className="relative w-full h-full bg-gradient-to-b from-[#101020] via-[#080812] to-[#0A0A0F] flex items-center justify-center">
              {/* Grid scanning lines */}
              <div className="absolute inset-0 bg-[linear-gradient(to_right,rgba(57,255,136,0.05)_1px,transparent_1px),linear-gradient(to_bottom,rgba(57,255,136,0.05)_1px,transparent_1px)] bg-[size:32px_32px]" />
              
              {/* Radar Sweeper */}
              <div className="w-64 h-64 rounded-full border border-[#39FF88]/30 relative flex items-center justify-center animate-spin duration-[4000ms]">
                <div className="w-48 h-48 rounded-full border border-[#00D4FF]/20" />
                <div className="absolute top-0 right-0 w-32 h-32 bg-gradient-to-br from-[#39FF88]/20 to-transparent rounded-tr-full" />
              </div>
            </div>
          )}

          {/* AR HUD Overlay */}
          <div className="absolute inset-0 pointer-events-none p-6 flex flex-col justify-between">
            
            {/* Top Compass Heading Bar */}
            <div className="flex items-center justify-between text-xs font-mono">
              <div className="px-3 py-1 rounded-full bg-black/60 border border-white/20 text-[#39FF88] flex items-center gap-1.5 backdrop-blur-md">
                <Compass className="w-3.5 h-3.5 animate-spin" />
                <span>HEADING: {compassBearing}° NE</span>
              </div>

              <div className="px-3 py-1 rounded-full bg-black/60 border border-white/20 text-[#00D4FF] backdrop-blur-md">
                AR TRACKING: LOCKED
              </div>
            </div>

            {/* Center Target Reticle & Floating 3D Waypoint Pin */}
            <div className="relative flex flex-col items-center justify-center">
              
              {/* Floating Spatial Pin in Vision */}
              {nearestStation && (
                <div className="mb-4 bg-white/95 px-4 py-3 rounded-2xl border-2 border-emerald-500 shadow-lg text-center space-y-1 backdrop-blur-xl pointer-events-auto">
                  <div className="flex items-center justify-center gap-1.5 text-xs font-bold text-emerald-700">
                    <Zap className="w-3.5 h-3.5 fill-emerald-600" />
                    <span>{nearestStation.name}</span>
                  </div>
                  <div className="text-2xl font-black font-display text-slate-900">180m Ahead</div>
                  <div className="text-[11px] text-slate-600 font-mono">
                    {nearestStation.connectors[0]?.powerKw}kW {nearestStation.connectors[0]?.type || 'CCS2'} &bull; {nearestStation.status.state}
                  </div>
                </div>
              )}

              {/* Crosshair */}
              <div className="relative w-24 h-24 flex items-center justify-center">
                <Crosshair className="w-16 h-16 text-[#00D4FF]/60 animate-pulse" />
                <div className="absolute w-2 h-2 rounded-full bg-[#39FF88]" />
              </div>

            </div>

            {/* Bottom Target Specs */}
            <div className="bg-white/95 p-4 rounded-2xl border border-slate-200 backdrop-blur-xl flex items-center justify-between pointer-events-auto shadow-xl">
              <div className="text-xs">
                <div className="text-slate-500 font-mono">NEAREST FAST CHARGER</div>
                <div className="font-bold text-slate-900 text-sm">{nearestStation?.name || 'Indiranagar Hub'}</div>
              </div>

              {nearestStation && (
                <a
                  href={getGoogleMapsDirUrl(
                    nearestStation.location.coordinates[1],
                    nearestStation.location.coordinates[0]
                  )}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="px-4 py-2 rounded-xl bg-gradient-to-r from-emerald-500 to-sky-500 text-white font-bold text-xs flex items-center gap-1.5 hover:scale-105 transition-all shadow-sm"
                >
                  <Navigation className="w-3.5 h-3.5" />
                  <span>Google Maps</span>
                </a>
              )}
            </div>

          </div>

          {/* Close Button */}
          <button
            onClick={onClose}
            className="absolute top-4 right-4 z-20 p-2.5 rounded-full bg-black/70 border border-white/20 text-white hover:bg-white/20 transition-all"
          >
            <X className="w-5 h-5" />
          </button>

        </div>

      </div>
    </div>
  );
};
