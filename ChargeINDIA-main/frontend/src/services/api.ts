import axios from 'axios';
import { 
  Station, 
  Checkin, 
  Review, 
  User, 
  RangeCopilotResponse, 
  DrainSimulationResponse,
  SavingsCalculationRequest,
  SavingsCalculationResponse,
  CommutePreset,
  BookableSlot,
  SlotBooking,
  CommunityPost,
  SupportedCity 
} from '../types';

const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE,
  timeout: 8000,
  headers: {
    'Content-Type': 'application/json',
  },
  paramsSerializer: {
    indexes: null,
  },
});

// Add auth token interceptor
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('chargeindia_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const stationApi = {
  getStations: async (params?: {
    lat?: number;
    lng?: number;
    radiusKm?: number;
    city?: string;
    connectorTypes?: string[];
    operators?: string[];
    minPowerKw?: number;
    status?: string[];
    amenities?: string[];
    maxPrice?: number;
    minRating?: number;
    open24x7?: boolean;
    availableOnly?: boolean;
    minFreshness?: number;
    sortBy?: string;
    search?: string;
    evModel?: string;
    vehicleType?: string;
  }): Promise<Station[]> => {
    try {
      const response = await api.get('/api/stations', { params });
      return response.data;
    } catch (err) {
      console.warn('API error, using cached fallback data', err);
      return [];
    }
  },

  getStationById: async (id: string, evModel?: string): Promise<Station | null> => {
    try {
      const response = await api.get(`/api/stations/${id}`, { params: { evModel } });
      return response.data;
    } catch (err) {
      return null;
    }
  },

  getCities: async (): Promise<SupportedCity[]> => {
    try {
      const response = await api.get('/api/stations/cities');
      return response.data;
    } catch (err) {
      return [
        { name: 'All India', count: 413, lat: 20.5937, lng: 78.9629 },
        { name: 'Bengaluru', count: 45, lat: 12.9716, lng: 77.5946 },
        { name: 'Delhi NCR', count: 45, lat: 28.6139, lng: 77.2090 },
        { name: 'Mumbai', count: 40, lat: 19.0760, lng: 72.8777 },
        { name: 'Hyderabad', count: 35, lat: 17.3850, lng: 78.4867 },
        { name: 'Pune', count: 30, lat: 18.5204, lng: 73.8567 },
        { name: 'Chennai', count: 30, lat: 13.0827, lng: 80.2707 },
        { name: 'Kolkata', count: 25, lat: 22.5726, lng: 88.3639 },
        { name: 'Ahmedabad', count: 25, lat: 23.0225, lng: 72.5714 },
        { name: 'Jaipur', count: 20, lat: 26.9124, lng: 75.7873 },
        { name: 'Kochi', count: 20, lat: 9.9312, lng: 76.2673 },
        { name: 'Chandigarh', count: 20, lat: 30.7333, lng: 76.7794 },
        { name: 'Lucknow', count: 20, lat: 26.8467, lng: 80.9462 },
        { name: 'Goa', count: 20, lat: 15.4909, lng: 73.8278 },
        { name: 'Expressways', count: 38, lat: 12.7209, lng: 77.2798 }
      ];
    }
  },

  addStation: async (data: any): Promise<any> => {
    const response = await api.post('/api/stations', data);
    return response.data;
  }
};

export const checkinApi = {
  submitCheckin: async (data: {
    stationId: string;
    status: string;
    queueCount: number;
    note?: string;
    connectorTypeUsed?: string;
    chargingSpeedActualKw?: number;
  }): Promise<any> => {
    const response = await api.post('/api/checkins', data);
    return response.data;
  },

  getRecentCheckins: async (): Promise<Checkin[]> => {
    try {
      const response = await api.get('/api/checkins/recent');
      return response.data;
    } catch (err) {
      return [];
    }
  }
};

export const reviewApi = {
  getReviews: async (stationId: string): Promise<Review[]> => {
    try {
      const response = await api.get(`/api/reviews/${stationId}`);
      return response.data;
    } catch (err) {
      return [];
    }
  },

  submitReview: async (data: any): Promise<any> => {
    const response = await api.post('/api/reviews', data);
    return response.data;
  }
};

export const copilotApi = {
  getVehicles: async (): Promise<any[]> => {
    try {
      const response = await api.get('/api/ai/vehicles');
      return response.data;
    } catch (err) {
      return [];
    }
  },

  calculateRangeCopilot: async (data: any): Promise<RangeCopilotResponse> => {
    const response = await api.post('/api/ai/range-copilot', data);
    return response.data;
  }
};

export const simulatorApi = {
  simulateDrain: async (data: any): Promise<DrainSimulationResponse> => {
    const response = await api.post('/api/simulator/drain', data);
    return response.data;
  }
};

export const savingsApi = {
  getPresets: async (): Promise<CommutePreset[]> => {
    try {
      const response = await api.get('/api/savings/presets');
      return response.data;
    } catch (err) {
      return [];
    }
  },

  calculate: async (data: SavingsCalculationRequest): Promise<SavingsCalculationResponse> => {
    const response = await api.post('/api/savings/calculate', data);
    return response.data;
  }
};

export const gamificationApi = {
  getLeaderboard: async (city?: string): Promise<User[]> => {
    try {
      const response = await api.get('/api/gamification/leaderboard', { params: { city } });
      return response.data;
    } catch (err) {
      return [];
    }
  },

  getBadges: async (): Promise<any[]> => {
    try {
      const response = await api.get('/api/gamification/badges');
      return response.data;
    } catch (err) {
      return [];
    }
  }
};

export const communityApi = {
  getFeed: async (): Promise<CommunityPost[]> => {
    try {
      const response = await api.get('/api/community/feed');
      return response.data;
    } catch (err) {
      return [];
    }
  },

  createPost: async (data: any): Promise<any> => {
    const response = await api.post('/api/community/posts', data);
    return response.data;
  },

  likePost: async (id: string): Promise<any> => {
    const response = await api.post(`/api/community/posts/${id}/like`);
    return response.data;
  }
};

export const adminApi = {
  getPendingStations: async (): Promise<any[]> => {
    const response = await api.get('/api/admin/pending-stations');
    return response.data;
  },

  approveStation: async (id: string): Promise<any> => {
    const response = await api.post(`/api/admin/stations/${id}/approve`);
    return response.data;
  },

  getFlaggedReviews: async (): Promise<any[]> => {
    const response = await api.get('/api/admin/flagged-reviews');
    return response.data;
  },

  getAnalytics: async (): Promise<any> => {
    const response = await api.get('/api/admin/analytics');
    return response.data;
  }
};

export const bookingsApi = {
  getSlots: async (stationId: string, date: string, connectorId?: string): Promise<{
    stationId: string;
    stationName: string;
    date: string;
    connector: any;
    slots: BookableSlot[];
  }> => {
    const response = await api.get('/api/bookings/slots', {
      params: { stationId, date, connectorId },
    });
    return response.data;
  },

  createBooking: async (data: {
    stationId: string;
    connectorId: string;
    bookingDate: string;
    timeSlot: string;
    durationMins: number;
    evModel?: string;
    vehicleNumber?: string;
  }): Promise<{
    success: boolean;
    message: string;
    xpAwarded: number;
    totalXp: number;
    booking: SlotBooking;
  }> => {
    const response = await api.post('/api/bookings', data);
    return response.data;
  },

  getMyBookings: async (): Promise<SlotBooking[]> => {
    try {
      const response = await api.get('/api/bookings/my');
      return response.data;
    } catch (err) {
      return [];
    }
  },

  cancelBooking: async (bookingId: string): Promise<{ success: boolean; booking: SlotBooking }> => {
    const response = await api.post(`/api/bookings/${bookingId}/cancel`);
    return response.data;
  }
};

export const authApi = {
  sendOtp: async (phone: string) => {
    const response = await api.post('/api/auth/send-otp', { phone });
    return response.data;
  },

  verifyOtp: async (data: { phone: string; otp: string; name?: string; evModel?: string; city?: string }) => {
    const response = await api.post('/api/auth/verify-otp', data);
    return response.data;
  },

  getMe: async (): Promise<User> => {
    const response = await api.get('/api/auth/me');
    return response.data;
  }
};
