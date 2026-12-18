---
name: state-prediction-tk01-h20
description: |
  Skill: Valve Delta Rules from Trajectory H20
---

```markdown
# Skill: Valve Delta Rules from Trajectory H20

## Supported Rules
- **V1 (A & B):**  
  - **HIGH (A > B):** Δ = [1, 0, 0, 0]  
    *Example:* Step 3 (A=8, B=6 → A > B → A↑1, B unchanged)  
  - **LOW/EQUAL:** Unobserved  

- **V2 (B & C):**  
  - **LOW (B < C):** Δ = [0, -1, +1, 0]  
    *Example:* Step 1 (B=7, C=9 → B < C → B↓1, C↑1)  
  - **HIGH/EQUAL:** Unobserved  

- **V3 (C & D):**  
  - **HIGH (C > D):** Δ = [0, 0, +1, 0]  
    *Example:* Steps 2, 4, 5, 7, 8 (C > D → C↑1, D unchanged)  
  - **LOW/EQUAL:** Unobserved  

## Unresolved Cases
- **V1:** No data for LOW (A < B) or EQUAL (A = B).  
- **V2:** No data for HIGH (B > C) or EQUAL (B = C).  
- **V3:** No data for LOW (C < D) or EQUAL (C = D).  

## Observations
- All observed deltas apply only to the assigned tanks (e.g., V1 affects A & B, V2 affects B & C, etc.).  
- The trajectory's failure (reward=0) does not invalidate the derived rules, as individual steps may still be correct.  
- No evidence rules out alternative deltas for unobserved cases.  
```
