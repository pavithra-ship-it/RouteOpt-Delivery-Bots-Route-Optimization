import React, { useEffect, useRef } from 'react'
import L from 'leaflet'
import 'leaflet/dist/leaflet.css'


export default function MapView({ locations, order }) {
const mapRef = useRef(null)


useEffect(() => {
if (!mapRef.current) {
mapRef.current = L.map('map', {
center: [20.5937, 78.9629],
zoom: 5
})
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
attribution: '© OpenStreetMap contributors'
}).addTo(mapRef.current)
}


const map = mapRef.current


// Clear markers
map.eachLayer(layer => {
if (layer instanceof L.Marker || layer instanceof L.Polyline) {
map.removeLayer(layer)
}
})


// Add markers
locations.forEach((loc, i) => {
if (loc.lat && loc.lon) {
L.marker([loc.lat, loc.lon]).addTo(map).bindPopup(`Stop ${i}`)
}
})


// Draw optimized route
if (order.length > 1) {
const routePoints = order.map(i => [locations[i].lat, locations[i].lon])
L.polyline(routePoints, { color: 'red' }).addTo(map)
}
}, [locations, order])


return (
<div
id="map"
style={{ width: '100%', height: '450px', marginTop: '16px', borderRadius: '6px' }}
></div>
)
}