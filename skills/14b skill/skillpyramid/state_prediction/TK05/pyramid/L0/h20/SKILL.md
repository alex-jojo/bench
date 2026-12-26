---
name: state-prediction-tk05-h20
description: |
  Skill: Valve Action Rules Based on Tank Comparisons
---

### Skill: Valve Action Rules Based on Tank Comparisons

**Supported Rules:**
- **V1 (A-B):**  
  - **EQUAL** → `[A-1, B, C, D]`  
  *(Observed in step 7: A=5→4, B=5→5)*  

- **V2 (B-C):**  
  - **LOW** → `[A+1, B, C+1, D]`  
  *(Observed in steps 3–5: B=6→6, C=9→10→11, A=2→3→4)*  

- **V3 (C-D):**  
  - **EQUAL** → `[A, B, C, D+1]`  
  *(Observed in step 1: D=8→9)*  
  - **LOW** → `[A, B-1, C+1, D+1]`  
  *(Observed in step 2: B=7→6, C=8→9, D=9→10)*  
  - **HIGH** → `[A, B-1, C, D-1]`  
  *(Observed in steps 6 and 8: B=6→5→4, D=10→9→8)*  

**Unresolved Cases:**  
- V1's **HIGH** or **LOW** cases (no steps where A ≠ B).  
- V2's **EQUAL** or **HIGH** cases (only **LOW** observed).  
- V3's **EQUAL** and **LOW** cases are confirmed, but **HIGH** is confirmed only in steps 6 and 8.  

**Trajectory Evidence:**  
- **H20** confirms the rules for V1 (EQUAL), V2 (LOW), and V3 (EQUAL, LOW, HIGH).  
- No contradictions in observed steps.  

**Application:**  
Use these deltas for the specified valve and comparison case. Unobserved cases (e.g., V1's HIGH) remain plausible but untested.
