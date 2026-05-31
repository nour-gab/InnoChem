import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useSessionStore } from '../store/session';

export const Screen2_Scenarios: React.FC = () => {
  const navigate = useNavigate();
  const { sessionId } = useSessionStore();
  const [scenarios, setScenarios] = useState<any[]>([]);

  useEffect(() => {
    // In a real app, you would fetch the scenarios using the sessionId.
    const mockScenarios = [
      { id: 1, name: 'Conservative', T: 100, P: 150, duration: 60, shap: { T: 10, P: -5 } },
      { id: 2, name: 'Recommended', T: 120, P: 200, duration: 45, shap: { T: 15, P: 5 } },
      { id: 3, name: 'Aggressive', T: 140, P: 250, duration: 30, shap: { T: 5, P: 15 } }
    ];
    setScenarios(mockScenarios);
  }, [sessionId]);

  const handleApprove = (scenarioId: number) => {
    // Implement API call to HitL gate 2
    navigate('/simulation');
  };

  return (
    <div className="p-8 max-w-4xl mx-auto">
      <h1 className="text-3xl font-bold mb-6">Process Scenarios</h1>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {scenarios.map(s => (
          <div key={s.id} className="border rounded p-6 shadow bg-white">
            <h2 className="text-xl font-semibold mb-2">{s.name}</h2>
            <p>Temperature: {s.T} °C</p>
            <p>Pressure: {s.P} bar</p>
            <p>Duration: {s.duration} min</p>
            <button 
              className="mt-4 px-4 py-2 bg-blue-600 text-white rounded w-full hover:bg-blue-700"
              onClick={() => handleApprove(s.id)}
            >
              Select & Approve
            </button>
          </div>
        ))}
      </div>
    </div>
  );
};