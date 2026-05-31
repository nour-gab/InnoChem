# InNOChem — SC-CO₂ Waterless Dyeing Optimizer

> **Hackathon**: InNOChem — IA appliquée à la Chimie Verte  
> **Theme**: Automated waterless dyeing via supercritical CO₂ (SC-CO₂)  

InNOChem is a 5-screen expert tool designed for textile engineers. It allows users to input a dye molecule (SMILES) and fabric parameters, and the system produces a validated SC-CO₂ process configuration. The pipeline is backed by ML predictions, kinetic simulation, and SHAP explanations, while enforcing explicit human approval at key decision gates.

## 🧠 Architecture & Pipeline

The backend relies on **FastAPI**, **LangGraph**, **ChromaDB**, and **Scikit-Learn/XGBoost**. The frontend uses **React (Vite)**, **Zustand**, and **Tailwind CSS**.

The pipeline executes through a state machine (LangGraph) involving five specialized agents separated by Human-In-The-Loop (HITL) gates:

1. **Molecular Screener (Agent 1)**: Computes RDKit descriptors, scores SC-CO₂ compatibility, and queries a local RAG vector DB for literature backing.
   * 🛑 *HITL Gate 1: Engineer reviews compatibility score.*
2. **Process Optimizer (Agent 2)**: Generates Conservative, Recommended, and Aggressive process scenarios (T, P, duration) using an ML regressor. Generates feature attributions via SHAP.
   * 🛑 *HITL Gate 2: Engineer selects a scenario.*
3. **Kinetic Simulator (Agent 3)**: Solves the Langmuir adsorption ODE to graph dye concentration over time, pinpointing the exact equilibrium moment.
4. **Risk Assessor (Agent 4)**: Predicts thermal, fixation, and instability risks. Generates automatic amber/red warnings based on thresholds.
   * 🛑 *HITL Gate 3: Engineer acknowledges risks.*
5. **Adaptive Learner (Agent 5)**: Offline agent. Takes empirical lab validation feedback from the end of the process and incrementally updates the model via `partial_fit` (SGD).

---

## 🚀 How to Run Locally

### 1. Prerequisites 
- **Python 3.11+**
- **Node.js 18+**
- Windows PowerShell or Bash terminal

### 2. Backend Setup
Open a terminal and navigate to the project root:
```powershell
# Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate

# Install dependencies (already executed)
pip install -r backend/requirements.txt
playwright install chromium

# OPTIONAL: Prepare Dummy Data 
# Make sure your real datasets exist (see 'What Needs to be Added' below)

# Train the initial ML Models & build RAG ChromaDB (run these once)
python -m backend.scripts.train_models
python -m backend.scripts.build_rag_index

# Start the FastAPI server
python -m uvicorn backend.api.main:app --reload --port 8000
```
*API Docs will be available at [http://localhost:8000/docs](http://localhost:8000/docs).*

### 3. Frontend Setup
Open a second terminal:
```powershell
cd frontend
npm run dev
```
*The app will be available at [http://localhost:5173](http://localhost:5173).*

---

## 🛠️ Project Status

The repository scaffolding and Core pipeline are fully wired up, including data layers and all 5 React screens.

### 1. Data Assets (Completed)
- **`backend/data/raw/dyeing_dataset.csv`**: Used the provided Excel/CSV schema (23 columns).
- **`backend/data/papers/`**: Implemented PyPDF2 chunking logic. Put `.pdf` scientific reports here for the Groq LangGraph agent to RAG against.

### 2. Implement Screens 2, 3, 4, 5 (Completed)
All screens are completely implemented in `frontend/src/pages/`:
- **`Screen1_Screening.tsx`**: Triggers pipeline via `POST /pipeline/start`.
- **`Screen2_Scenarios.tsx`**: Built out.
- **`Screen3_Simulation.tsx`**: Uses `Recharts` to draw Kinetic arrays.
- **`Screen4_Risk.tsx`**: Visualizes thermal, fixation, instability risks.
- **`Screen5_Export.tsx`**: Provides the Feedback forms.

### 3. Polish the Machine Learning Models
- You might need to tune hyperparameters or replace models in `train_models.py` for deeper prediction accuracy.
- Adaptive Agent placeholder created. Can implement SGD batch updates safely.

## 🏆 Presentation & Pitch Advice
Make sure to emphasize:
1. **Transparence (XAI)**: SHAP integration.
2. **Chem-Engineering**: PDE solving coupled with Peng-Robinson EOS.
3. **Innovation**: Non-bypassable HITL logic + real-time offline feedback (`partial_fit`).