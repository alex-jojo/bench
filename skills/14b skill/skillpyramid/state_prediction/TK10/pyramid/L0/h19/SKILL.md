---
name: state-prediction-tk10-h19
description: |
  Skill: Valve Action Rules from Observed Trajectory H19
---

### Skill: Valve Action Rules from Observed Trajectory H19

**Supported Rules:**
- **V1 (A-B) in HIGH (A > B):** Applies delta [**+1, 0, -1, +1**]. Confirmed in steps 2, 4–7 (e.g., `[6,2,8,5]` → `[7,3,6,6]`).
- **V3 (C-D) in HIGH (C > D):** Applies delta [**0, +1, -1, 0**]. Confirmed in step 1 (e.g., `[6,2,8,5]` → `[6,3,7,5]`).
- **V2 (B-C) in LOW (B < C):** Applies delta [**0, 0, 0, +1**]. Confirmed in step 3 (e.g., `[7,3,6,6]` → `[7,3,6,7]`).

**Unresolved Cases:**
- **V1 (A-B) in LOW (A < B) or EQUAL (A = B):** Untested; no evidence rules out alternative deltas.
- **V2 (B-C) in HIGH (B > C) or EQUAL (B = C):** Untested; no evidence rules out alternative deltas.
- **V3 (C-D) in LOW (C < D) or EQUAL (C = D):** Untested; no evidence rules out alternative deltas.

**Observations:** The trajectory H19 confirms specific valve-comparison-case rules but does not exhaustively test all possibilities. The observed steps align with the derived rules, but untested scenarios (e.g., V1 in LOW) remain plausible.
