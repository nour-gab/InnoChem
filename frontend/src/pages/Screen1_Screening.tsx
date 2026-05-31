import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { useSessionStore } from "@/store/session";
import { api } from "@/lib/api";
import { Card } from "@/components/ui/Card";
import { Button } from "@/components/ui/Button";
import { HITLGate } from "@/components/HITLGate";

export function Screen1_Screening() {
  const navigate = useNavigate();
  const { setSessionId, setMolecularProfile, approveGate } = useSessionStore();
  const [smiles, setSmiles] = useState("");
  const [loading, setLoading] = useState(false);
  const [profile, setProfile] = useState<any>(null);
  const [gateBlocked, setGateBlocked] = useState(true);

  const handleAnalyze = async () => {
    setLoading(true);
    try {
      const res = await api.post("/pipeline/start", { smiles, polyester_pct: 100, cotton_pct: 0, dye_conc_owf: 2.0 });
      setSessionId(res.data.session_id);
      setMolecularProfile(res.data.molecular_profile);
      setProfile(res.data.molecular_profile);
      setGateBlocked(false);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  const handleProceed = () => {
    approveGate(1);
    navigate("/scenarios");
  };

  return (
    <div className="p-8 max-w-4xl mx-auto">
      <h1 className="text-3xl font-bold mb-6">Molecular Screening</h1>
      <Card className="p-6">
        <textarea value={smiles} onChange={(e) => setSmiles(e.target.value)} className="border p-2 w-full rounded focus:outline-none focus:ring-2 focus:ring-blue-500" placeholder="Enter SMILES" />
        <Button onClick={handleAnalyze} loading={loading} className="mt-4 text-white bg-blue-600 px-6 py-2 rounded hover:bg-blue-700">Analyze Molecule</Button>
      </Card>
      {profile && <div className="mt-4 bg-white shadow rounded p-6"><h2 className="text-xl font-semibold">Compatibility Score: {profile.compatibility_score}</h2></div>}
      <div className="mt-8">
        <HITLGate gateId={1} blocked={gateBlocked} label="Proceed to Optimization" description="Review molecular compatibility and RAG insights before optimizing process parameters." onProceed={handleProceed} />
      </div>
    </div>
  );
}
