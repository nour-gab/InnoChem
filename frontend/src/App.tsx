import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { Screen1_Screening } from './pages/Screen1_Screening';
import { Screen2_Scenarios } from './pages/Screen2_Scenarios';
import { Screen3_Simulation } from './pages/Screen3_Simulation';
import { Screen4_Risk } from './pages/Screen4_Risk';
import { Screen5_Export } from './pages/Screen5_Export';

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Screen1_Screening />} />
        <Route path="/scenarios" element={<Screen2_Scenarios />} />
        <Route path="/simulation" element={<Screen3_Simulation />} />
        <Route path="/risk" element={<Screen4_Risk />} />
        <Route path="/export" element={<Screen5_Export />} />
      </Routes>
    </Router>
  );
}

export default App;
