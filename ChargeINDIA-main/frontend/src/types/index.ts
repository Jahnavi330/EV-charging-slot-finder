export type ConnectorType = 
  | 'CCS2'
  | 'Type2'
  | 'Bharat DC-001'
  | 'GB/T'
  | 'Ather Grid'
  | '15A Socket'
  | 'CHAdeMO';

export type StationStatus = 'FREE' | 'OCCUPIED' | 'QUEUE' | 'SLOW' | 'BROKEN' | 'ICED';

export type FreshnessLabel = 'Fresh' | 'Recent' | 'Decaying' | 'Stale';

export interface GeoPoint {
  type: string;
  coordinates: [number, number]; // [lng, lat]
}

export interface Connector {
  id: string;
  type: ConnectorType;
  powerKw: number;
  totalCount: number;
  availableCount: number;
  pricePerKwh: number;
  pricePerMin: number;
  flatParkingFee: number;
}

export interface LiveStatus {
  state: StationStatus;
  queueCount: number;
  lastReportedAt: string;
  freshnessScore: number;
  freshnessLabel: FreshnessLabel;
  confidence: number;
  reportedBy?: string;
  reportedByBadge?: string;
  note?: string;
  photoUrl?: string;
}

export type VehicleCategory = 'all' | '4w' | '2w' | '3w';

export interface Station {
  id: string;
  name: string;
  operator: string;
  location: GeoPoint;
  address: string;
  landmark?: string;
  city: string;
  state: string;
  pincode: string;
  connectors: Connector[];
  amenities: string[];
  rating: number;
  reviewCount: number;
  status: LiveStatus;
  isApproved: boolean;
  photos: string[];
  operatingHours: string;
  contactPhone?: string;
  createdAt: string;
  distanceKm?: number;
  effectiveCostPerKm?: number;
  vehicleTypes?: string[]; // ['4W', '2W']
}

export interface Badge {
  id: string;
  name: string;
  icon: string;
  description: string;
  tier?: string;
  unlockedAt?: string;
}

export interface User {
  id: string;
  phone: string;
  name: string;
  city: string;
  evModel: string;
  evBatteryKwh: number;
  evClaimedRangeKm: number;
  evRealRangeKm: number;
  xp: number;
  level: number;
  rankTitle: string;
  badges: Badge[];
  checkinsCount: number;
  stationsAddedCount: number;
  reviewsCount: number;
  isVerifiedDriver: boolean;
  isAdmin: boolean;
}

export interface Checkin {
  id: string;
  stationId: string;
  stationName?: string;
  city?: string;
  userId: string;
  userName: string;
  userBadge: string;
  status: StationStatus;
  queueCount: number;
  note?: string;
  photoUrl?: string;
  connectorTypeUsed?: string;
  chargingSpeedActualKw?: number;
  timestamp: string;
  xpAwarded: number;
  freshnessScore: number;
}

export interface Review {
  id: string;
  stationId: string;
  userId: string;
  userName: string;
  userBadge: string;
  rating: number;
  connectorType?: string;
  evModel?: string;
  comment: string;
  photos: string[];
  chargingSpeedDeliveredKw?: number;
  costPaidInr?: number;
  waitingTimeMins?: number;
  createdAt: string;
  likes: number;
  isVerifiedCharge: boolean;
  fraudScore: number;
  isFlagged: boolean;
  flagReason?: string;
}

export interface ChargingStopRecommendation {
  station: Station;
  distanceFromStartKm: number;
  arrivalSocPercent: number;
  recommendedChargeToSocPercent: number;
  kwhToCharge: number;
  estimatedChargingTimeMinutes: number;
  departureSocPercent: number;
  costInr: number;
  amenitiesNearby: string[];
  whyThisStop: string;
}

export interface BatteryProfilePoint {
  distanceKm: number;
  socPercent: number;
  elevationMeters: number;
  isChargingStop: boolean;
  locationName?: string;
}

export interface RangeCopilotResponse {
  tripDistanceKm: number;
  estimatedDurationMinutes: number;
  startingSocPercent: number;
  projectedArrivalSocWithoutCharging: number;
  verdict: string;
  verdictType: 'SAFE' | 'CAUTION' | 'CRITICAL';
  verdictAdvice: string;
  totalStopsRecommended: number;
  recommendedStops: ChargingStopRecommendation[];
  batteryProfile: BatteryProfilePoint[];
  baselineWhPerKm: number;
  actualAdjustedWhPerKm: number;
  impactBreakdown: Record<string, string>;
}

export interface DrainSimulationResponse {
  claimedRangeKm: number;
  estimatedRealRangeKm: number;
  rangeLossPercentage: number;
  baselineWhKm: number;
  adjustedWhKm: number;
  breakdownLosses: Record<string, number>;
  costPerKmInr: number;
  monthlyEnergyKwh?: number;
  monthlyChargingCostInr?: number;
  estimatedMonthlySavingsVsPetrolInr?: number;
  comparisonInsights: string[];
}

export type SortOption = 'distance' | 'power' | 'price' | 'rating' | 'freshness';

export interface SavingsCalculationRequest {
  evModel: string;
  dailyCommuteKm: number;
  weekendTripsKm: number;
  homeChargingSharePct: number;
  homeElectricityRateInr: number;
  publicDcRateInr: number;
  acUsagePct: number;
  compareFuelType: 'Petrol' | 'Diesel' | 'CNG';
  fuelPriceInrPerLitre: number;
  iceMileageKmPerLitre: number;
  evMonthlyMaintenanceInr?: number;
  iceMonthlyMaintenanceInr?: number;
}

export interface MonthlyProjectionPoint {
  month: string;
  evCumulativeInr: number;
  iceCumulativeInr: number;
  cumulativeSavingsInr: number;
}

export interface SavingsCalculationResponse {
  evModel: string;
  category: string;
  batteryKwh: number;
  monthlyDistanceKm: number;
  annualDistanceKm: number;
  baselineWhPerKm: number;
  adjustedConsumptionWhPerKm: number;
  monthlyEnergyKwh: number;
  homeChargingKwh: number;
  publicFastChargingKwh: number;
  effectiveBlendedRateInr: number;
  evMonthlyChargingCostInr: number;
  evMonthlyTotalCostInr: number;
  iceMonthlyFuelCostInr: number;
  iceMonthlyTotalCostInr: number;
  monthlySavingsInr: number;
  annualSavingsInr: number;
  fiveYearSavingsInr: number;
  evCostPerKmInr: number;
  iceCostPerKmInr: number;
  savingsPercentage: number;
  monthlyCo2SavedKg: number;
  treesEquivalentPerYear: number;
  monthlyBreakdown: MonthlyProjectionPoint[];
  tariffTip: string;
}

export interface CommutePreset {
  id: string;
  label: string;
  subtitle: string;
  evModel: string;
  dailyCommuteKm: number;
  weekendTripsKm: number;
  homeChargingSharePct: number;
  homeElectricityRateInr: number;
  publicDcRateInr: number;
  acUsagePct: number;
  compareFuelType: 'Petrol' | 'Diesel' | 'CNG';
  fuelPriceInrPerLitre: number;
  iceMileageKmPerLitre: number;
}

export interface BookableSlot {
  timeSlot: string;
  period: string;
  discountPct: number;
  totalBays: number;
  availableBays: number;
  state: 'AVAILABLE' | 'FAST_FILLING' | 'FULL';
  isBookedByYou: boolean;
}

export interface SlotBooking {
  id: string;
  bookingCode: string;
  stationId: string;
  stationName: string;
  stationAddress: string;
  stationLat: number;
  stationLng: number;
  operator: string;
  userId: string;
  userName: string;
  evModel: string;
  vehicleNumber?: string;
  connectorId: string;
  connectorType: string;
  powerKw: number;
  pricePerKwh: number;
  bookingDate: string;
  timeSlot: string;
  durationMins: number;
  estimatedKwh: number;
  estimatedCostInr: number;
  pinCode: string;
  status: 'CONFIRMED' | 'CANCELLED' | 'COMPLETED';
  createdAt: string;
}

export interface CommunityPost {
  id: string;
  userId: string;
  userName: string;
  userBadge: string;
  title: string;
  content: string;
  evModel: string;
  routeTaken?: string;
  stationTaggedId?: string;
  stationTaggedName?: string;
  efficiencyWhKm?: number;
  photos: string[];
  tags: string[];
  likesCount: number;
  commentsCount: number;
  comments: {
    id: string;
    userId: string;
    userName: string;
    userBadge: string;
    text: string;
    createdAt: string;
  }[];
  createdAt: string;
}

export interface SupportedCity {
  name: string;
  count: number;
  lat: number;
  lng: number;
}
