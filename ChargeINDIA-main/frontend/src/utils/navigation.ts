export function getGoogleMapsDirUrl(
  destLat: number,
  destLng: number,
  origin?: { lat: number; lng: number } | null,
  vehicleCategory?: 'all' | '4w' | '2w' | '3w'
): string {
  const params = new URLSearchParams({
    api: '1',
    destination: `${destLat},${destLng}`,
    travelmode: vehicleCategory === '2w' ? 'two-wheeler' : 'driving',
  });
  if (origin) {
    params.set('origin', `${origin.lat},${origin.lng}`);
  }
  return `https://www.google.com/maps/dir/?${params.toString()}`;
}

export function getGoogleMapsRouteUrl(
  startLat: number,
  startLng: number,
  destLat: number,
  destLng: number,
  waypoints: Array<{ lat: number; lng: number }> = []
): string {
  const params = new URLSearchParams({
    api: '1',
    origin: `${startLat},${startLng}`,
    destination: `${destLat},${destLng}`,
    travelmode: 'driving',
  });
  if (waypoints.length > 0) {
    params.set(
      'waypoints',
      waypoints.map((w) => `${w.lat},${w.lng}`).join('|')
    );
  }
  return `https://www.google.com/maps/dir/?${params.toString()}`;
}
