import React from 'react';
import { useNavigate } from 'react-router-dom';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend } from 'recharts';

export const Screen3_Simulation: React.FC = () => {
  const navigate = useNavigate();

  // Mock Kinetic Simulation Data
  const mockData = Array.from({ length: 20 }).map((_, i) => ({
    time: i * 5,
    concentration: 1 - Math.exp(-0.1 * i * 5)
  }));

  const handleNext = () => {
    navigate('/risk');
  };

  return (
    <div className="p-8 max-w-4xl mx-auto">
      <h1 className="text-3xl font-bold mb-6">Kinetic Simulation</h1>
      <div className="bg-white p-6 shadow rounded mb-6">
        <LineChart width={700} height={400} data={mockData} margin={{ top: 5, right: 20, bottom: 5, left: 0 }}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="time" label={{ value: 'Time (min)', position: 'insideBottomRight', offset: -5 }} />
          <YAxis label={{ value: 'Concentration (owf)', angle: -90, position: 'insideLeft' }} />
          <Tooltip />
          <Legend />
          <Line type="monotone" dataKey="concentration" stroke="#8884d8" />
        </LineChart>
      </div>
      <button 
        className="px-6 py-3 bg-blue-600 text-white font-bold rounded"
        onClick={handleNext}
      >
        Proceed to Risk Assessment
      </button>
    </div>
  );
};