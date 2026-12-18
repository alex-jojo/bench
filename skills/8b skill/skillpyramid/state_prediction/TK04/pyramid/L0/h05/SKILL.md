---
name: state-prediction-tk04-h05
description: |
  Skill: Valve Delta Rules for Comparison Cases
---

### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **V1 (A and B):**
  - **EQUAL** (A = B): Apply delta `[-1, 0, +1, 0]` (A decreases by 1, C increases by 1).
- **V2 (B and C):**
  - **LOW** (B < C): Apply delta `[0, 0, 0, +1]` (D increases by 1).
- **V3 (C and D):**
  - **EQUAL** (C = D): Apply delta `[0, 0, 0, +1]` (D increases by 1).

**Observations:**
- **Trajectory H05** confirms these rules:
  - **V3 (EQUAL)**: C=5, D=5 → D increases to 6 (delta `[0,0,0,+1]`).
  - **V1 (EQUAL)**: A=4, B=4 → A decreases to 3, C increases to 6 (delta `[-1,0,+1,0]`).
  - **V2 (LOW)**: B=4, C=6 → D increases to 8 (delta `[0,0,0,+1]`).

**Unresolved Cases:**
- **V1** (HIGH/LOW comparisons): No evidence to determine deltas.
- **V2** (HIGH comparisons): No evidence to determine deltas.
- **V3** (HIGH/LOW comparisons): No evidence to determine deltas.

**Applicability:**
- These rules apply only to the observed cases. Other scenarios (e.g., V1 with HIGH) remain untested and could follow different patterns. Always clamp levels to zero after applying deltas.
