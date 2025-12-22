import React, { useState } from 'react';
import axios from 'axios';
import { motion, AnimatePresence } from 'framer-motion';
import { MapPin, Home, Activity, CheckCircle, Smartphone, DollarSign, X } from 'lucide-react';
import { MapContainer, TileLayer, Marker, useMapEvents } from 'react-leaflet';
import 'leaflet/dist/leaflet.css';

// Fix Leaflet marker icons
import L from 'leaflet';
import icon from 'leaflet/dist/images/marker-icon.png';
import iconShadow from 'leaflet/dist/images/marker-shadow.png';

let DefaultIcon = L.icon({
  iconUrl: icon,
  shadowUrl: iconShadow,
  iconSize: [25, 41],
  iconAnchor: [12, 41]
});
L.Marker.prototype.options.icon = DefaultIcon;

// Map Picker Component
const LocationPicker = ({ onLocationSelect }) => {
  const [position, setPosition] = useState([19.9975, 73.7898]); // Default Nashik

  const LocationMarker = () => {
    useMapEvents({
      click(e) {
        setPosition([e.latlng.lat, e.latlng.lng]);
        onLocationSelect(e.latlng.lat, e.latlng.lng);
      },
    });
    return position === null ? null : (
      <Marker position={position}></Marker>
    );
  };

  return (
    <div className="h-64 w-full rounded-lg overflow-hidden relative z-0">
      <MapContainer center={position} zoom={13} scrollWheelZoom={false} style={{ height: '100%', width: '100%' }}>
        <TileLayer
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
          url="https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png"
        />
        <LocationMarker />
      </MapContainer>
      <div className="absolute bottom-2 left-2 bg-black/70 text-xs p-1 rounded z-[1000]">
        Lat: {position[0].toFixed(4)}, Lon: {position[1].toFixed(4)}
      </div>
    </div>
  );
};

const App = () => {
  const [formData, setFormData] = useState({
    BHK: 2,
    total_sqft: 1000,
    house_condition: 'Good',
    latitude: 19.9975,
    longitude: 73.7898
  });
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [showMap, setShowMap] = useState(false);

  const handlePredict = async () => {
    setLoading(true);
    try {
      const response = await axios.post('http://127.0.0.1:5001/predict', formData);
      // Simulate slight delay for effect
      setTimeout(() => {
        setResult(response.data);
        setLoading(false);
      }, 1500);
    } catch (error) {
      console.error("Prediction failed", error);
      setLoading(false);
      alert("Failed to get prediction. Ensure backend is running.");
    }
  };

  const formatCurrency = (val) => {
    return new Intl.NumberFormat('en-IN', {
      style: 'currency',
      currency: 'INR',
      maximumSignificantDigits: 3
    }).format(val);
  };

  return (
    <div className="min-h-screen bg-zeo-dark text-white font-sans relative overflow-hidden">
      {/* Background */}
      <div className="absolute inset-0 z-0">
        {/* Background Image */}
        <img src="/bg.png" className="w-full h-full object-cover opacity-60" />
        <div className="absolute inset-0 bg-gradient-to-br from-gray-900 via-gray-900/40 to-black opacity-80"></div>
      </div>

      <div className="relative z-10 container mx-auto px-4 py-8 flex flex-col items-center justify-center min-h-screen">

        <motion.div
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          className="text-center mb-10"
        >
          <h1 className="text-5xl md:text-7xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-purple-600 tracking-tighter mb-4">
            ZEO<span className="font-light text-white">ESTIMATE</span>
          </h1>
          <p className="text-xl text-gray-400 max-w-2xl mx-auto">
            AI-Powered Real Estate Valuation for the Modern Era.
          </p>
        </motion.div>

        <motion.div
          initial={{ opacity: 0, scale: 0.9 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ duration: 0.5 }}
          className="glass-panel rounded-2xl p-8 w-full max-w-lg"
        >
          {/* Form */}
          <div className="space-y-6">

            {/* Location */}
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-2">Location</label>
              <div
                onClick={() => setShowMap(!showMap)}
                className="input-field flex items-center justify-between cursor-pointer hover:bg-white/10"
              >
                <div className="flex items-center gap-3">
                  <MapPin className="text-zeo-blue w-5 h-5" />
                  <span>{formData.latitude.toFixed(4)}, {formData.longitude.toFixed(4)}</span>
                </div>
                <span className="text-xs text-blue-400">Change</span>
              </div>

              <AnimatePresence>
                {showMap && (
                  <motion.div
                    initial={{ height: 0, opacity: 0 }}
                    animate={{ height: "auto", opacity: 1 }}
                    exit={{ height: 0, opacity: 0 }}
                    className="mt-2"
                  >
                    <LocationPicker onLocationSelect={(lat, lng) => setFormData({ ...formData, latitude: lat, longitude: lng })} />
                  </motion.div>
                )}
              </AnimatePresence>
            </div>

            <div className="grid grid-cols-2 gap-4">
              {/* BHK */}
              <div>
                <label className="block text-sm font-medium text-gray-300 mb-2">Bedrooms (BHK)</label>
                <div className="relative">
                  <Home className="absolute left-3 top-3.5 text-gray-500 w-4 h-4" />
                  <select
                    value={formData.BHK}
                    onChange={(e) => setFormData({ ...formData, BHK: Number(e.target.value) })}
                    className="input-field pl-10 appearance-none text-black"
                    style={{ colorScheme: 'dark' }} // Attempt to fix select arrow in dark mode
                  >
                    {[1, 2, 3, 4, 5, 6].map(n => <option key={n} value={n} className="text-black">{n} BHK</option>)}
                  </select>
                </div>
              </div>

              {/* Condition */}
              <div>
                <label className="block text-sm font-medium text-gray-300 mb-2">Condition</label>
                <div className="relative">
                  <Activity className="absolute left-3 top-3.5 text-gray-500 w-4 h-4" />
                  <select
                    value={formData.house_condition}
                    onChange={(e) => setFormData({ ...formData, house_condition: e.target.value })}
                    className="input-field pl-10 appearance-none text-black"
                  >
                    {['New', 'Good', 'Fair', 'Old'].map(c => <option key={c} value={c} className="text-black">{c}</option>)}
                  </select>
                </div>
              </div>
            </div>

            {/* Sqft */}
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-2">Total Area (Sq. Ft)</label>
              <input
                type="number"
                value={formData.total_sqft}
                onChange={(e) => setFormData({ ...formData, total_sqft: Number(e.target.value) })}
                className="input-field"
              />
              <input
                type="range"
                min="300" max="5000"
                value={formData.total_sqft}
                onChange={(e) => setFormData({ ...formData, total_sqft: Number(e.target.value) })}
                className="w-full mt-2 h-1 bg-gray-600 rounded-lg appearance-none cursor-pointer"
              />
            </div>

            {/* Submit */}
            <button
              onClick={handlePredict}
              disabled={loading}
              className="w-full bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-500 hover:to-purple-500 text-white font-bold py-4 rounded-xl shadow-lg transition-transform transform hover:scale-[1.02] active:scale-95 disabled:opacity-50 flex items-center justify-center gap-2"
            >
              {loading ? (
                <div className="w-6 h-6 border-2 border-white/30 border-t-white rounded-full animate-spin"></div>
              ) : (
                <>
                  <DollarSign className="w-5 h-5" />
                  Get Estimate
                </>
              )}
            </button>

          </div>
        </motion.div>
      </div>

      {/* Result Modal Overlay */}
      <AnimatePresence>
        {result && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 z-50 flex items-center justify-center bg-black/80 backdrop-blur-sm p-4"
          >
            <motion.div
              initial={{ scale: 0.8, y: 50 }}
              animate={{ scale: 1, y: 0 }}
              exit={{ scale: 0.8, y: 50 }}
              className="bg-gray-900 border border-gray-700 w-full max-w-md rounded-3xl p-8 relative shadow-2xl overflow-hidden"
            >
              {/* Close Button */}
              <button
                onClick={() => setResult(null)}
                className="absolute top-4 right-4 text-gray-400 hover:text-white"
              >
                <X className="w-6 h-6" />
              </button>

              {/* Decor */}
              <div className="absolute top-0 left-0 w-full h-2 bg-gradient-to-r from-blue-500 to-purple-500"></div>

              <div className="text-center">
                <div className="inline-flex items-center justify-center w-16 h-16 rounded-full bg-green-500/20 text-green-400 mb-4">
                  <CheckCircle className="w-8 h-8" />
                </div>
                <h2 className="text-gray-400 uppercase tracking-widest text-xs font-bold mb-2">Estimated Market Value</h2>
                <h3 className="text-5xl font-bold text-white mb-6">
                  {formatCurrency(result.estimated_price)}
                </h3>

                <div className="bg-gray-800/50 rounded-xl p-4 mb-6 text-left space-y-2">
                  <div className="flex justify-between text-sm">
                    <span className="text-gray-500">Location Cluster</span>
                    <span className="text-gray-300">Zone {result.details.cluster_id}</span>
                  </div>
                  <div className="flex justify-between text-sm">
                    <span className="text-gray-500">Confidence Range</span>
                    <span className="text-gray-300">
                      {formatCurrency(result.estimated_price * 0.95)} - {formatCurrency(result.estimated_price * 1.05)}
                    </span>
                  </div>
                </div>

                <button
                  onClick={() => setResult(null)}
                  className="w-full bg-gray-800 hover:bg-gray-700 text-white font-semibold py-3 rounded-lg transition-colors"
                >
                  Recalculate
                </button>
              </div>
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
};

export default App;
