import React, { useState } from 'react';

export default function App() {
  const [inputs, setInputs] = useState({
    Ti: 4,
    Tf: 120,
    I: 60000,
    m_dot: 1,
    T_wall_max: 600,
    material: 'nichrome'
  });

  const [results, setResults] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setInputs(prev => ({
      ...prev,
      [name]: name === 'material' ? value : Number(value)
    }));
  };

  const handleCalculate = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError("");
    setResults(null);

    try {
      // Send the inputs to the Python Backend
      const response = await fetch('http://127.0.0.1:5000/api/optimize', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(inputs)
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || "Failed to calculate.");
      }

      setResults(data);
    } catch (err) {
      setError(err.message || "Failed to connect to the Python server.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ fontFamily: 'system-ui, sans-serif', maxWidth: '800px', margin: '0 auto', padding: '20px' }}>
      <h1 style={{ textAlign: 'center', color: '#333' }}>Electro-Thermal Optimizer</h1>
      
      <form onSubmit={handleCalculate} style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '15px', background: '#f5f5f5', padding: '20px', borderRadius: '8px' }}>
        <label>Initial Temp [°C]: <input type="number" name="Ti" value={inputs.Ti} onChange={handleChange} style={{width: '100%'}} /></label>
        <label>Final Temp [°C]: <input type="number" name="Tf" value={inputs.Tf} onChange={handleChange} style={{width: '100%'}} /></label>
        <label>Current [A]: <input type="number" name="I" value={inputs.I} onChange={handleChange} style={{width: '100%'}} /></label>
        <label>Mass Flow [kg/s]: <input type="number" name="m_dot" value={inputs.m_dot} onChange={handleChange} step="0.1" style={{width: '100%'}} /></label>
        <label>Max Wall Temp [°C]: <input type="number" name="T_wall_max" value={inputs.T_wall_max} onChange={handleChange} style={{width: '100%'}} /></label>
        <label>Material: 
          <select name="material" value={inputs.material} onChange={handleChange} style={{width: '100%', padding: '2px'}}>
            <option value="nichrome">Nichrome 80/20</option>
            <option value="ss304">Stainless Steel 304</option>
            <option value="inconel718">Inconel 718</option>
            <option value="titanium">Titanium (Grade 2)</option>
            <option value="tungsten">Tungsten</option>
          </select>
        </label>
        <button type="submit" disabled={loading} style={{ gridColumn: 'span 2', padding: '10px', background: '#007BFF', color: 'white', border: 'none', borderRadius: '4px', cursor: 'pointer', fontSize: '16px' }}>
          {loading ? "Calculating..." : "Run Optimization Engine"}
        </button>
      </form>

      {error && <div style={{ background: '#ffebee', color: '#c62828', padding: '15px', marginTop: '20px', borderRadius: '5px' }}><strong>Error:</strong> {error}</div>}

      {results && !error && (
        <div style={{ marginTop: '20px' }}>
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '15px' }}>
            <div style={{ background: '#e3f2fd', padding: '15px', borderRadius: '8px' }}>
              <h3>Geometry</h3>
              <p><strong>Inner Dia (Di):</strong> {results.Di.toFixed(4)} m</p>
              <p><strong>Outer Dia (De):</strong> {results.De.toFixed(4)} m</p>
              <p><strong>Thickness (th):</strong> {results.th.toFixed(4)} m</p>
              <p><strong>Total Length:</strong> {results.l_tot.toFixed(2)} m</p>
            </div>
            <div style={{ background: '#fff3e0', padding: '15px', borderRadius: '8px' }}>
              <h3>System Requirements</h3>
              <p><strong>Transit Time:</strong> {results.t_tot.toFixed(2)} s</p>
              <p><strong>Voltage:</strong> {results.V.toFixed(2)} V</p>
              <p><strong>Total Mass:</strong> {results.M_s.toFixed(2)} kg</p>
              <p><strong>Outer Wall Temp:</strong> {results.T_wall_out.toFixed(2)} °C</p>
            </div>
          </div>

          <div style={{ marginTop: '20px', padding: '20px', textAlign: 'center', borderRadius: '8px', color: '#fff', background: results.is_safe ? '#2e7d32' : '#c62828' }}>
            <h2>{results.is_safe ? "MATERIAL SAFE" : "MATERIAL FAILURE"}</h2>
            <p>{results.message}</p>
          </div>
        </div>
      )}
    </div>
  );
}