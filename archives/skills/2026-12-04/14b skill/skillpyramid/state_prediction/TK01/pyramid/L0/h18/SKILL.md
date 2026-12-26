---
name: state-prediction-tk01-h18
description: |
  Skill: Valve Action Outcomes from Observed Trajectory H18
---

### Skill: Valve Action Outcomes from Observed Trajectory H18

**Supported Rules:**
- **V2 (B vs C):**
  - **EQUAL (B=C):** `[0, 0, +1, 0]` (e.g., step 1: B=6, C=6 → C increases by 1).
  - **LOW (B < C):** `[0, -1, +1, -1]` (e.g., steps 3–4: B=6, C=8 → B decreases by 1, C increases by 1, D decreases by 1).
- **V1 (A vs B):**
  - **HIGH (A > B):** `[+1, 0, +1, 0]` (e.g., steps 5–6: A=6, B=4 → A increases by 1, C increases by 1).
- **V3 (C vs D):**
  - **HIGH (C > D):** `[+1, 0, +1, 0]` (e.g., step 2: C=7, D=2 → A increases by 1, C increases by 1).

**Unresolved Cases:**
- **V2 (B vs C):** No observed cases for **HIGH (B > C)**.
- **V1 (A vs B):** No observed cases for **EQUAL (A=B)** or **LOW (A < B)**.
- **V3 (C vs D):** No observed cases for **EQUAL (C=D)** or **LOW (C < D)**.

**Observations from H18:**  
The trajectory confirms specific four-tank changes for the tested comparison cases. However, untested scenarios (e.g., V2 when B > C) remain uncertain. Future actions should avoid assuming rules for unobserved conditions.
