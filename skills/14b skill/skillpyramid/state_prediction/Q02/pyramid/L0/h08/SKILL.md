---
name: state-prediction-q02-h08
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Observed Rules:**
1. **K1 (B)**:
   - **Split Case (B cards in different halves)**: Swaps **positions 1 ↔ 4** and **positions 2 ↔ 3**.
     - *Example*: Trajectory H08, step 3: B cards at positions 3 and 4 → after K1, positions 1 and 4 swapped, positions 2 and 3 swapped.
     - *Example*: Trajectory H08, step 4: B cards at positions 1 and 4 → same swaps applied.

2. **K2 (G)**:
   - **Split Case (G cards in different halves)**: Swaps **positions 3 ↔ 6**.
     - *Example*: Trajectory H08, step 1: G cards at positions 2 and 4 → after K2, positions 3 and 6 swapped (R40 ↔ B51).

3. **K3 (R)**:
   - **BOTH_RIGHT Case (R cards in positions 4–6)**: Swaps **positions 1 ↔ 4**.
     - *Example*: Trajectory H08, step 2: R cards at positions 5 and 6 → after K3, positions 1 and 4 swapped (B70 ↔ G11).

**Unresolved Cases:**
- **K1 (B)**: No data for **BOTH_LEFT** (both B cards in positions 1–3) or **BOTH_RIGHT** (both B cards in positions 4–6).
- **K2 (G)**: No data for **BOTH_LEFT** or **BOTH_RIGHT**.
- **K3 (R)**: No data for **Split** or **BOTH_LEFT**.

**Actionability:**
- Use the confirmed rules for their specific cases. Avoid assuming behavior for untested scenarios (e.g., K1 with B cards in the same half).
