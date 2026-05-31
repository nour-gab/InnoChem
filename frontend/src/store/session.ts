import { create } from 'zustand';

interface SessionState {
  sessionId: string | null;
  gates: Record<string, string>;
  setSessionId: (id: string) => void;
  setMolecularProfile: (profile: any) => void;
  approveGate: (gateId: number) => void;
}

export const useSessionStore = create<SessionState>((set) => ({
  sessionId: null,
  gates: {},
  setSessionId: (id) => set({ sessionId: id }),
  setMolecularProfile: (profile) => set({ }),
  approveGate: (gateId) => set((state) => ({ gates: { ...state.gates, [`gate_${gateId}`]: 'approved' } })),
}));
