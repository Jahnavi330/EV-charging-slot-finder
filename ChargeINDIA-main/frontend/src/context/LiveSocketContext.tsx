import React, { createContext, useContext, useEffect, useState, useRef } from 'react';
import { Checkin, LiveStatus } from '../types';

interface StationUpdateEvent {
  stationId: string;
  status: LiveStatus;
  message?: string;
}

interface LiveSocketContextType {
  isConnected: boolean;
  latestCheckin: Checkin | null;
  stationUpdates: Record<string, LiveStatus>;
  sendPing: () => void;
}

const LiveSocketContext = createContext<LiveSocketContextType | undefined>(undefined);

export const LiveSocketProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [isConnected, setIsConnected] = useState(false);
  const [latestCheckin, setLatestCheckin] = useState<Checkin | null>(null);
  const [stationUpdates, setStationUpdates] = useState<Record<string, LiveStatus>>({});
  const socketRef = useRef<WebSocket | null>(null);

  useEffect(() => {
    const wsUrl = import.meta.env.VITE_WS_URL || 'ws://localhost:8000/ws/live-status';
    
    let reconnectTimeout: any;

    const connectWebSocket = () => {
      try {
        const ws = new WebSocket(wsUrl);
        socketRef.current = ws;

        ws.onopen = () => {
          setIsConnected(true);
          console.log('⚡ Connected to ChargeIndia Live Status WebSocket');
        };

        ws.onmessage = (event) => {
          try {
            const data = JSON.parse(event.data);
            if (data.type === 'STATION_STATUS_UPDATED') {
              setStationUpdates((prev) => ({
                ...prev,
                [data.stationId]: data.status,
              }));
            } else if (data.type === 'NEW_CHECKIN_BROADCAST') {
              setLatestCheckin(data.checkin);
            }
          } catch (e) {
            // Ignored non-json
          }
        };

        ws.onclose = () => {
          setIsConnected(false);
          // Try reconnecting after 4s
          reconnectTimeout = setTimeout(connectWebSocket, 4000);
        };

        ws.onerror = () => {
          ws.close();
        };
      } catch (err) {
        setIsConnected(false);
      }
    };

    connectWebSocket();

    return () => {
      clearTimeout(reconnectTimeout);
      if (socketRef.current) {
        socketRef.current.close();
      }
    };
  }, []);

  const sendPing = () => {
    if (socketRef.current && socketRef.current.readyState === WebSocket.OPEN) {
      socketRef.current.send('ping');
    }
  };

  return (
    <LiveSocketContext.Provider value={{ isConnected, latestCheckin, stationUpdates, sendPing }}>
      {children}
    </LiveSocketContext.Provider>
  );
};

export const useLiveSocket = () => {
  const context = useContext(LiveSocketContext);
  if (!context) throw new Error('useLiveSocket must be used within a LiveSocketProvider');
  return context;
};
