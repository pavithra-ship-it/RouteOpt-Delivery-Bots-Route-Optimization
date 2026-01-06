// src/components/RoutePlanner.jsx
import React, { useState, useRef } from "react";
import axios from "axios";
import MapView from "./MapView"; // re-use the MapView component from your frontend
import Papa from "papaparse";

export default function RoutePlanner() {
  const [locations, setLocations] = useState([]);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const fileRef = useRef();

  function addLocation() {
    setLocations([...locations, { lat: "", lon: "" }]);
  }

  function updateLoc(i, field, val) {
    const copy = [...locations];
    copy[i][field] = val;
    setLocations(copy);
  }

  function removeLoc(i) {
    const copy = locations.filter((_, idx) => idx !== i);
    setLocations(copy);
  }

  async function optimize() {
    try {
      // Clean input and validate
      const cleaned = locations
        .map((l) => ({ lat: parseFloat(l.lat), lon: parseFloat(l.lon) }))
        .filter((p) => Number.isFinite(p.lat) && Number.isFinite(p.lon));
      if (cleaned.length < 2) {
        alert("Please provide at least two valid stops.");
        return;
      }
      setLoading(true);
      const res = await axios.post("/api/optimize", { locations: cleaned });
      setResult(res.data);
    } catch (err) {
      console.error(err);
      alert("Optimization failed. See console for details.");
    } finally {
      setLoading(false);
    }
  }

  function onFileChange(e) {
    const f = e.target.files[0];
    if (!f) return;
    Papa.parse(f, {
      header: true,
      skipEmptyLines: true,
      complete: (results) => {
        // Accept columns named lat,lon or latitude,longitude
        const parsed = results.data.map((r) => {
          const lat = r.lat ?? r.latitude ?? r.Lat ?? r.Latitude;
          const lon = r.lon ?? r.longitude ?? r.Lon ?? r.Longitude;
          return { lat: lat?.toString() ?? "", lon: lon?.toString() ?? "" };
        });
        setLocations(parsed);
      },
      error: (err) => {
        console.error(err);
        alert("CSV parse failed");
      },
    });
  }

  function clearAll() {
    setLocations([]);
    setResult(null);
    if (fileRef.current) fileRef.current.value = null;
  }

  return (
    <div style={{ padding: 16 }}>
      <h2>Route Planner</h2>

      <div style={{ marginBottom: 12 }}>
        <input type="file" accept=".csv" onChange={onFileChange} ref={fileRef} />
        <button onClick={addLocation} style={{ marginLeft: 8 }}>
          Add Stop
        </button>
        <button onClick={clearAll} style={{ marginLeft: 8 }}>
          Clear
        </button>
      </div>

      <div style={{ marginBottom: 12 }}>
        {locations.map((l, i) => (
          <div key={i} style={{ marginBottom: 6 }}>
            <input
              placeholder="Latitude"
              value={l.lat}
              onChange={(e) => updateLoc(i, "lat", e.target.value)}
              style={{ width: 120 }}
            />
            <input
              placeholder="Longitude"
              value={l.lon}
              onChange={(e) => updateLoc(i, "lon", e.target.value)}
              style={{ width: 120, marginLeft: 8 }}
            />
            <button onClick={() => removeLoc(i)} style={{ marginLeft: 8 }}>
              Remove
            </button>
          </div>
        ))}
      </div>

      <div style={{ marginBottom: 12 }}>
        <button onClick={optimize} disabled={loading}>
          {loading ? "Optimizing..." : "Optimize Route"}
        </button>
        <button
          onClick={() => {
            // highlight order on map by setting result to null then refetch
            if (result) setResult({ ...result, order: result.order });
          }}
          style={{ marginLeft: 8 }}
        >
          Refresh Map
        </button>
      </div>

      {result && (
        <div style={{ marginBottom: 12 }}>
          <h3>Result</h3>
          <div>
            <strong>Total time (s):</strong> {result.total_time_s?.toFixed(2)}
          </div>
          <div>
            <strong>Order:</strong> {JSON.stringify(result.order)}
          </div>
        </div>
      )}

      <MapView locations={locations} order={result?.order || []} />
    </div>
  );
}
