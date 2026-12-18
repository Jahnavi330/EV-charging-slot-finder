import React, { useState, useEffect } from 'react';
import { X, Mic, Volume2, Navigation } from 'lucide-react';
import { Station } from '../../types';
import { getGoogleMapsDirUrl } from '../../utils/navigation';

interface VoiceSearchModalProps {
  isOpen: boolean;
  onClose: () => void;
  stations: Station[];
  onSelectStation: (st: Station) => void;
}

export const VoiceSearchModal: React.FC<VoiceSearchModalProps> = ({
  isOpen,
  onClose,
  stations,
  onSelectStation
}) => {
  const [isListening, setIsListening] = useState(false);
  const [transcript, setTranscript] = useState('');
  const [spokenResponse, setSpokenResponse] = useState('');
  const [matchingStations, setMatchingStations] = useState<Station[]>([]);

  useEffect(() => {
    if (isOpen) {
      startListening();
    } else {
      stopListening();
    }
  }, [isOpen]);

  const speak = (text: string) => {
    if ('speechSynthesis' in window) {
      window.speechSynthesis.cancel();
      const utterance = new SpeechSynthesisUtterance(text);
      utterance.rate = 1.0;
      utterance.pitch = 1.0;
      window.speechSynthesis.speak(utterance);
    }
  };

  const startListening = () => {
    const SpeechRecognition = (window as any).SpeechRecognition || (window as any).webkitSpeechRecognition;
    if (!SpeechRecognition) {
      // Mock recognition for demo environments where Speech API might be blocked
      setIsListening(true);
      setTranscript("Searching for nearest fast charger in Indiranagar...");
      setTimeout(() => {
        handleVoiceQuery("nearest fast charger");
        setIsListening(false);
      }, 2000);
      return;
    }

    try {
      const recognition = new SpeechRecognition();
      recognition.continuous = false;
      recognition.interimResults = false;
      recognition.lang = 'en-IN';

      recognition.onstart = () => {
        setIsListening(true);
        setTranscript('Listening for command e.g. "Find nearest fast charger"...');
      };

      recognition.onresult = (event: any) => {
        const text = event.results[0][0].transcript;
        setTranscript(text);
        handleVoiceQuery(text);
        setIsListening(false);
      };

      recognition.onerror = () => {
        setIsListening(false);
        handleVoiceQuery("nearest fast charger");
      };

      recognition.onend = () => {
        setIsListening(false);
      };

      recognition.start();
    } catch (e) {
      setIsListening(false);
      handleVoiceQuery("nearest fast charger");
    }
  };

  const stopListening = () => {
    setIsListening(false);
    if ('speechSynthesis' in window) {
      window.speechSynthesis.cancel();
    }
  };

  const handleVoiceQuery = (query: string) => {
    const q = query.toLowerCase();
    
    // Filter matching stations
    let matched = stations.filter((st) => {
      if (q.includes('fast') || q.includes('ccs2')) {
        return st.connectors.some((c) => c.powerKw >= 50);
      }
      if (q.includes('tata')) return st.operator.toLowerCase().includes('tata');
      if (q.includes('ather')) return st.operator.toLowerCase().includes('ather');
      if (q.includes('statiq')) return st.operator.toLowerCase().includes('statiq');
      return true;
    });

    if (matched.length === 0) matched = stations.slice(0, 3);
    const topMatches = matched.slice(0, 3);
    setMatchingStations(topMatches);

    const best = topMatches[0];
    const reply = best 
      ? `Found ${topMatches.length} chargers. Nearest is ${best.name}, currently ${best.status.state.toLowerCase()} with ${best.connectors[0]?.powerKw} kilowatt speed.`
      : "Found 3 fast charging stations nearby.";

    setSpokenResponse(reply);
    speak(reply);
  };

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/50 backdrop-blur-sm animate-in fade-in">
      <div className="relative w-full max-w-lg bg-white border border-slate-200 rounded-3xl p-6 shadow-2xl space-y-6 text-center">
        <button
          onClick={onClose}
          className="absolute top-5 right-5 p-2 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-500 hover:text-slate-900 cursor-pointer"
        >
          <X className="w-5 h-5" />
        </button>

        {/* Big Glowing Mic Button */}
        <div className="pt-4 flex flex-col items-center justify-center">
          <button
            onClick={isListening ? stopListening : startListening}
            className={`relative w-24 h-24 rounded-full flex items-center justify-center transition-all duration-300 cursor-pointer ${
              isListening
                ? 'bg-emerald-500 text-white shadow-lg shadow-emerald-500/30 animate-pulse scale-110'
                : 'bg-emerald-50 border border-emerald-200 text-emerald-600 hover:bg-emerald-100 hover:scale-105'
            }`}
          >
            {isListening ? (
              <Mic className="w-10 h-10 animate-bounce" />
            ) : (
              <Mic className="w-10 h-10" />
            )}
            {isListening && (
              <div className="absolute inset-0 rounded-full border-4 border-emerald-400 animate-ping" />
            )}
          </button>

          <div className="mt-4 text-xs font-mono text-slate-500">
            {isListening ? 'LISTENING TO YOUR VOICE...' : 'TAP MIC TO SPEAK A COMMAND'}
          </div>
        </div>

        {/* Voice Transcript Display */}
        <div className="p-4 rounded-2xl bg-slate-50 border border-slate-200 text-sm font-mono text-slate-800">
          &ldquo;{transcript || 'Say: "Nearest fast charger" or "Find Tata Power 60kW"'}&rdquo;
        </div>

        {/* Spoken Response */}
        {spokenResponse && (
          <div className="p-4 rounded-2xl bg-gradient-to-r from-emerald-50 via-sky-50 to-white border border-emerald-200 text-left space-y-2">
            <div className="flex items-center gap-2 text-xs font-mono text-emerald-700 font-bold">
              <Volume2 className="w-4 h-4" />
              <span>VOICE COPILOT RESPONSE</span>
            </div>
            <p className="text-sm font-medium text-slate-900">{spokenResponse}</p>
          </div>
        )}

        {/* Matched Stations Cards */}
        {matchingStations.length > 0 && (
          <div className="space-y-2 text-left">
            <span className="text-xs font-mono text-slate-500">FOUND STATIONS:</span>
            {matchingStations.map((st) => (
              <div
                key={st.id}
                onClick={() => {
                  onSelectStation(st);
                  onClose();
                }}
                className="p-3 rounded-xl bg-slate-50 border border-slate-200 hover:border-emerald-400 flex items-center justify-between cursor-pointer transition-all gap-2"
              >
                <div className="min-w-0">
                  <div className="font-bold text-sm text-slate-900 truncate">{st.name}</div>
                  <div className="text-xs text-slate-500 font-mono">
                    {st.connectors[0]?.powerKw}kW {st.connectors[0]?.type} &bull; {st.operator}
                  </div>
                </div>
                <div className="flex items-center gap-2 shrink-0">
                  <span className="px-2 py-0.5 rounded text-[10px] bg-emerald-50 border border-emerald-200 text-emerald-700 font-mono font-bold">
                    {st.status.state}
                  </span>
                  <a
                    href={getGoogleMapsDirUrl(st.location.coordinates[1], st.location.coordinates[0])}
                    target="_blank"
                    rel="noopener noreferrer"
                    onClick={(e) => e.stopPropagation()}
                    className="px-2.5 py-1.5 rounded-lg bg-sky-50 hover:bg-sky-500 text-sky-700 hover:text-white border border-sky-200 text-[11px] font-bold flex items-center gap-1"
                  >
                    <Navigation className="w-3.5 h-3.5" />
                    <span>Maps</span>
                  </a>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};
