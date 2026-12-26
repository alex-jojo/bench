---
name: state-prediction-tk01-h01
description: |
  Skill: Valve Action Rules from Trajectory H01
---

### Skill: Valve Action Rules from Trajectory H01

**Observed Rules:**
- **V1 (A-B):** When **A > B (HIGH)**, apply `[+1, 0, +1, 0]` (e.g., steps 1 and 4).
- **V2 (B-C):** When **B > C (HIGH)**, apply `[0, +1, 0, +1]` (e.g., steps 2 and 5).
- **V3 (C-D):** When **C < D (LOW)**, apply `[-1, 0, -1, +1]` (e.g., steps 3 and 6).

**Applicability:**
- These rules are confirmed by the trajectory's steps (e.g., H01 steps 1–6). Each valve’s effect is consistent with its assigned comparison case and observed deltas.

**Unresolved Cases:**
- No evidence for **EQUAL** or **LOW/HIGH** cases for V1/V2 or other scenarios for V3. Alternative explanations (e.g., different deltas for EQUAL) remain possible but untested here. 

**Note:** A single trajectory cannot establish universal rules; these are provisional based on observed transitions.
