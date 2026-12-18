---
name: state-prediction-tk09-h12
description: |
  Skill: Valve Delta Rules for [A, B, C, D] Tanks
---

### Skill: Valve Delta Rules for [A, B, C, D] Tanks

**Supported Rules:**
1. **Valve V1 (A-B):**  
   - **Comparison LOW (A < B):**  
     Delta vector: `[0, -1, -1, 0]`  
     *Example:* Step 1: `[6,9,6,4] → [6,8,5,4]` (A: 0, B: -1, C: -1, D: 0).  
   - **Unresolved:** No data for HIGH (A > B) or EQUAL (A = B).

2. **Valve V2 (B-C):**  
   - **Comparison HIGH (B > C):**  
     Delta vector: `[0, +1, -1, +1]`  
     *Example:* Step 3: `[6,8,6,4] → [6,9,5,5]` (B: +1, C: -1, D: +1).  
   - **Unresolved:** No data for LOW (B < C) or EQUAL (B = C).

3. **Valve V3 (C-D):**  
   - **Comparison HIGH (C > D) or EQUAL (C = D):**  
     Delta vector: `[0, 0, +1, 0]`  
     *Example:* Step 2: `[6,8,5,4] → [6,8,6,4]` (C: +1).  
     *Example:* Step 4: `[6,9,5,5] → [5,8,6,5]` (C: +1).  
   - **Unresolved:** No data for LOW (C < D).

**Observations:**  
- The delta vectors are applied to all four tanks simultaneously, even if the valve only connects two.  
- The trajectory does not provide data for all comparison cases (e.g., V1 HIGH, V2 LOW, V3 LOW).  
- The reward of 0 indicates the goal was not achieved, but the rules are inferred from the observed steps.  

**Unresolved Cases:**  
- V1 in HIGH or EQUAL.  
- V2 in LOW or EQUAL.  
- V3 in LOW.  

This skill applies to the given instance and highlights the observed rules while noting unresolved scenarios.
