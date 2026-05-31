# InNOChem Platform Test Scenarios

Use these simulated scenarios to test the frontend UI flow and ensure the sleek, minimalist aesthetics map correctly to your data points. They cover varying edge cases across the LangGraph machine learning pipeline.

---

## 🧪 Scenario 1: The "Golden Run" (Easy Success)
**Objective:** Test the ideal flow where the dye easily dissolves and fixes in SC-CO2.

*   **Step 1: Molecular Screening**
    *   **Input SMILES:** `Cc1ccc(cc1)N=Nc2c(O)ccc3ccccc23` (Disperse Orange 3 analogue)
    *   **Expected Score:** 0.92 (High Compatibility)
    *   **Action:** Proceed to optimization.
*   **Step 2: Scenarios & Optimization**
    *   **Conservative:** T=100°C, P=150 bar, 60 min.
    *   **Recommended:** T=115°C, P=210 bar, 40 min. (Choose this)
    *   **Aggressive:** T=130°C, P=280 bar, 25 min.
*   **Step 3: Kinetic Simulation**
    *   Expect a smooth, rapid hyperbolic curve reaching saturation (~96% owf) at exactly 38 minutes.
*   **Step 4: Risk Assessment**
    *   **Thermal Risk:** Low (Sage Green)
    *   **Fixation Risk:** Low (Sage Green)
    *   **Instability Risk:** Low (Sage Green)
    *   **Action:** Acknowledge and Export.

---

## 🧪 Scenario 2: High Thermal Fragility (Moderate Warning)
**Objective:** Test the UI's handling of cautious warning states (Muted Violet).

*   **Step 1: Molecular Screening**
    *   **Input SMILES:** `O=C1C(NC2=CC=CC=C2)=C(Br)C(=O)C3=C1C=CC=C3` (Brominated derivative)
    *   **Expected Score:** 0.65 (Borderline Compatibility)
    *   **Action:** Proceed cautiously.
*   **Step 2: Scenarios & Optimization**
    *   **Conservative:** T=85°C, P=200 bar, 90 min. (Choose this)
    *   **Recommended:** T=105°C, P=250 bar, 55 min. (Warning: high T drops fixation)
    *   **Aggressive:** *Not recommended*
*   **Step 3: Kinetic Simulation**
    *   Curve should visually plateau much earlier, maxing out at roughly ~75% owf. Slower rate constant.
*   **Step 4: Risk Assessment**
    *   **Thermal Risk:** Medium (Muted Violet) - Molecule degrades above 110°C.
    *   **Fixation Risk:** Medium (Muted Violet) - Heavy halogens impede diffusion.
    *   **Instability Risk:** Low (Sage Green)

---

## 🧪 Scenario 3: Process Failure (The "Red Flag")
**Objective:** Test how the Aesthetic Brown high-risk styling renders when a process is unviable.

*   **Step 1: Molecular Screening**
    *   **Input SMILES:** `[Na+].[O-]S(=O)(=O)c1ccc(N=Nc2c(O)ccc3ccccc23)cc1` (Acid Orange 7 - Salt)
    *   **Expected Score:** 0.12 (Extremely Incompatible)
    *   **Action:** Engineer overrides the gate to force testing.
*   **Step 2: Scenarios & Optimization**
    *   **All Scenarios** will require extreme pressures (>350 bar) to achieve even marginal solubility.
*   **Step 3: Kinetic Simulation**
    *   Flatline curve. Concentration peaks at <5% owf regardless of time simulating.
*   **Step 4: Risk Assessment**
    *   **Thermal Risk:** High (Aesthetic Brown)
    *   **Fixation Risk:** High (Aesthetic Brown) - Salts do not dissolve in non-polar SC-CO2.
    *   **Instability Risk:** High (Aesthetic Brown)

---

## 📝 Demo Lab Feedback (For Screen 5)
In Screen 5, paste the following inputs to test the offline Adaptive Learner feedback UI:
*   *For Scenario 1:* "Achieved 97% fixation at 115C. Color depth slightly exceeded theoretical model. Smooth run."
*   *For Scenario 3:* "Total failure. Reactor clogged with undissolved salt precipitating on the vessel floor as predicted. Yield 0%."