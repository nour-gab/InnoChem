import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';

export const Screen4_Risk: React.FC = () => {
  const navigate = useNavigate();
  const [acknowledged, setAcknowledged] = useState(false);

  const mockRisks = {
    thermal: 'High',
    fixation: 'Low',
    instability: 'Medium'
  };

  const colorMap: Record<string, string> = {
    'High': 'text-red-600 bg-red-100',
    'Medium': 'text-yellow-600 bg-yellow-100',
    'Low': 'text-green-600 bg-green-100'
  };

  const handleApprove = () => {
    navigate('/export');
  };

  return (
    <div className="p-8 max-w-4xl mx-auto">
      <h1 className="text-3xl font-bold mb-6">Risk Assessment</h1>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        {Object.entries(mockRisks).map(([risk, level]) => (
          <div key={risk} className={`p-6 border rounded shadow ${colorMap[level]}`}>
            <h2 className="text-xl font-bold capitalize">{risk} Risk</h2>
            <p className="text-2xl mt-4">{level}</p>
          </div>
        ))}
      </div>
      <div className="mb-6 flex items-center">
        <input 
          type="checkbox" 
          id="acknowledge" 
          className="mr-3 w-5 h-5"
          checked={acknowledged}
          onChange={(e) => setAcknowledged(e.target.checked)}
        />
        <label htmlFor="acknowledge" className="text-lg">I acknowledge the risks highlighted above.</label>
      </div>
      <button 
        className="px-6 py-3 bg-blue-600 text-white font-bold rounded disabled:opacity-50"
        disabled={!acknowledged}
        onClick={handleApprove}
      >
        Approve & Export Configuration
      </button>
    </div>
  );
};