import React, { useState } from 'react';
import { useSessionStore } from '../store/session';

export const Screen5_Export: React.FC = () => {
  const { sessionId } = useSessionStore();
  const [feedback, setFeedback] = useState('');

  const handleExport = () => {
    // Call the GET /export/{sessionId} API
    alert('Exporting session configuration to PDF/JSON...');
  };

  const handleFeedback = (e: React.FormEvent) => {
    e.preventDefault();
    // Call the POST /feedback API
    alert('Feedback submitted. 🚀 The adaptive learner agent will process this data.');
    setFeedback('');
  };

  return (
    <div className="p-8 max-w-4xl mx-auto">
      <h1 className="text-3xl font-bold mb-6">Export & Feedback</h1>
      
      <div className="bg-white p-6 shadow rounded mb-8">
        <h2 className="text-xl font-semibold mb-4">Export Validated Configuration</h2>
        <button 
          onClick={handleExport}
          className="px-4 py-2 bg-green-600 text-white rounded hover:bg-green-700 font-bold"
        >
          Download Configuration Report
        </button>
      </div>

      <div className="bg-white p-6 shadow rounded">
        <h2 className="text-xl font-semibold mb-4">Lab Validation Feedback</h2>
        <p className="mb-4 text-gray-600">Enter the actual results after executing the dye process to improve future ML predictions via partial_fit.</p>
        <form onSubmit={handleFeedback} className="flex flex-col">
          <textarea 
            rows={4}
            value={feedback}
            onChange={(e) => setFeedback(e.target.value)}
            className="border p-3 rounded mb-4 focus:outline-none focus:ring-2 focus:ring-blue-500"
            placeholder="Feedback data (eg. Achieved 95% fixation at 120C)"
            required
          />
          <button 
            type="submit"
            className="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 font-bold w-1/4"
          >
            Submit Feedback
          </button>
        </form>
      </div>
    </div>
  );
};