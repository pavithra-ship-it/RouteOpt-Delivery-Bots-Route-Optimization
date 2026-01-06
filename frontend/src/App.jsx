import React, { useState } from 'react'
copy[i][field] = val
setLocations(copy)
}


async function optimize() {
const cleaned = locations.map(l => ({ lat: parseFloat(l.lat), lon: parseFloat(l.lon) }))
const res = await axios.post('/api/optimize', { locations: cleaned })
setResult(res.data)
}


return (
<div style={{ padding: 24 }}>
<h1>RouteOpt — Delivery Bots</h1>


<button onClick={addLocation}>Add Stop</button>


{locations.map((l, i) => (
<div key={i}>
<input
placeholder="Latitude"
value={l.lat}
onChange={e => updateLoc(i, 'lat', e.target.value)}
/>
<input
placeholder="Longitude"
value={l.lon}
onChange={e => updateLoc(i, 'lon', e.target.value)}
/>
</div>
))}


<button onClick={optimize}>Optimize Route</button>


{result && (
<div>
<h3>Optimized Order</h3>
<pre>{JSON.stringify(result, null, 2)}</pre>
</div>
)}


<MapView locations={locations} order={result?.order || []} />
</div>
)
}