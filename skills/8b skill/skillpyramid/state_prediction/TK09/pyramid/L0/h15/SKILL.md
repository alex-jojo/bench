---
name: state-prediction-tk09-h15
description: |
  Skill: Valve Rule Inference from Trajectory Evidence
---

### Skill: Valve Rule Inference from Trajectory Evidence

**Supported Rules:**
1. **Valve V3 (C & D):**  
   - **LOW (C < D):** Δ = [-1, 0, 0, +1]  
     *Observed in steps 1, 3, 5, 8.*  
     *Example: [9,10,5,6] → [8,10,5,7] (C=5 < D=6 → ΔA=-1, ΔD=+1).*

2. **Valve V1 (A & B):**  
   - **LOW (A < B):** Δ = [0, -1, -1, 0]  
     *Observed in step 2.*  
     *Example: [8,10,5,7] → [8,9,4,7] (A=8 < B=10 → ΔB=-1, ΔC=-1).*

3. **Valve V2 (B & C):**  
   - **HIGH (B > C):** Δ = [0, +1, -1, +1]  
     *Observed in steps 4, 6, 7.*  
     *Example: [7,9,4,8] → [7,10,3,9] (B=9 > C=4 → ΔB=+1, ΔC=-1, ΔD=+1).*

**Unresolved Cases:**  
- **V1 (EQUAL or HIGH):** No evidence in trajectory.  
- **V2 (EQUAL or LOW):** No evidence in trajectory.  
- **V3 (EQUAL or HIGH):** No evidence in trajectory.  

**Key Observations:**  
- The trajectory uses only specific comparison cases for each valve.  
- The rules are deterministic for observed cases but cannot generalize to untested scenarios.  
- All changes are applied simultaneously to all four tanks, even if the valve connects only two.  

**Example Trajectory (H15):**  
- **Step 2 (V1, LOW):** [8,10,5,7] → [8,9,4,7] (ΔB=-1, ΔC=-1).  
- **Step 4 (V2, HIGH):** [7,9,4,8] → [7,10,3,9] (ΔB=+1, ΔC=-1, ΔD=+1).  
- **Step 8 (V3, LOW):** [6,12,1,12] → [5,12,1,13] (ΔA=-1, ΔD=+1).  

**Conclusion:**  
The rules derived are valid for the observed cases but cannot rule out alternative behaviors for untested comparisons. Future tasks must account for this limitation.
