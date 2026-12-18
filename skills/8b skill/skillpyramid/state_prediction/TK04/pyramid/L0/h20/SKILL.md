---
name: state-prediction-tk04-h20
description: |
  Skill: Valve Delta Rules for Comparison Cases
---

### Skill: Valve Delta Rules for Comparison Cases  
**Applicability:** Based on the provided trajectory, the following rules are supported for the valves and comparison cases. Unresolved cases are noted as untested possibilities.  

1. **Valve V1 (A-B):**  
   - **LOW (A < B):** Delta = `[0, +1, 0, 0]`  
     *Example:* When opened in LOW case (A=7, B=8), B increases by 1 (from 8→9), others unchanged.  
   - **Unresolved:** No data for HIGH (A > B) or EQUAL (A = B).  

2. **Valve V2 (B-C):**  
   - **HIGH (B > C):** Delta = `[+1, -1, +1, 0]`  
     *Example:* When opened in HIGH case (B=9, C=5), B decreases by 1 (9→8), C increases by 1 (5→6), A increases by 1 (6→7).  
   - **LOW (B < C):** Delta = `[0, 0, 0, +1]`  
     *Example:* When opened in LOW case (B=6, C=7), D increases by 1 (6→7).  
   - **Unresolved:** No data for EQUAL (B = C).  

3. **Valve V3 (C-D):**  
   - **HIGH (C > D):** Delta = `[0, -1, 0, +1]`  
     *Example:* When opened in HIGH case (C=6, D=4), B decreases by 1 (9→8), D increases by 1 (4→5).  
   - **Unresolved:** No data for LOW (C < D) or EQUAL (C = D).  

**Key Observations:**  
- **Delta vectors apply to all four tanks** (A, B, C, D) simultaneously, even if the valve connects only two.  
- **Comparison cases** are determined by the left tank (e.g., for V2, B vs. C).  
- **Untested cases** (e.g., EQUAL for V2 or V3) cannot be ruled out but are not supported by the given trajectory.  

**Unresolved Possibilities:**  
- Could a valve’s delta vector vary further based on other factors (e.g., tank levels beyond the connected pair)?  
- Are there scenarios where a valve’s delta vector includes non-zero changes for tanks not directly connected?  

**Citations:**  
- Trajectory ID: H20  
- Steps: 1 (V2-HIGH), 2 (V1-LOW), 3 (V3-HIGH), 5 (V2-HIGH), 6 (V2-LOW), 7 (V2-LOW), 8 (V2-LOW).
