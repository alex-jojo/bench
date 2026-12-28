---
name: state-prediction-tk04-h11
description: |
  Skill: Valve Delta Rules from Trajectory H11
---

```markdown
### Skill: Valve Delta Rules from Trajectory H11

**Supported Rules:**
- **V1 (A/B):**  
  - **HIGH (A > B):** Δ = [1, 0, 0, 0]  
    (Step 2: A increased by 1, B/C/D unchanged.)
- **V2 (B/C):**  
  - **HIGH (B > C):** Δ = [1, -1, 1, 0]  
    (Step 1: B decreased by 1, C increased by 1, A/D unchanged.)  
  - **LOW (B < C):** Δ = [0, 0, 0, 1]  
    (Step 4: D increased by 1, B/C unchanged.)
- **V3 (C/D):**  
  - **LOW (C < D):** Δ = [0, 0, 1, -1]  
    (Step 3: C increased by 1, D decreased by 1.)

**Unresolved Cases:**  
- **EQUAL comparisons** for all valves (V1, V2, V3) lack data. No trajectory steps show equal tank pairs, so deltas for EQUAL cases cannot be inferred.

**Evidence:**  
- Trajectory H11 (steps 1–4) confirms the above rules for HIGH/LOW cases.  
- Reward of 0 indicates the goal [8,1,2,5] was not achieved, but individual steps followed the derived rules.

**Alternative Explanations:**  
- For EQUAL comparisons, deltas could vary (e.g., no change, or partial adjustments), but no evidence exists to confirm.  
- The final state [7,2,3,4] after step 4 may not align with the goal, but steps 1–4 correctly applied the known rules.
```
