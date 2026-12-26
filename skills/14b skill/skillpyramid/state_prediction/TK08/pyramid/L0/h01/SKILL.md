---
name: state-prediction-tk08-h01
description: |
  Skill: Valve Action Effects Based on Comparison Cases
---

### Skill: Valve Action Effects Based on Comparison Cases

**Established Rules:**
- **V1 (A-B):**
  - **LOW (A < B):** `[0, -1, 0, +1]` (e.g., step H01.1: [3,4,4,5] → [3,3,4,6]).
  - **EQUAL (A = B):** `[1, -1, -1, 0]` (e.g., step H01.2: [3,3,4,6] → [4,2,3,6]).
  - **HIGH (A > B):** `[0, +1, 0, 0]` (e.g., step H01.3: [4,2,3,6] → [4,3,3,6]).

- **V3 (C-D):**
  - **LOW (C < D):** `[-1, 0, -1, +1]` (e.g., step H01.4: [4,3,3,6] → [3,3,2,7]).

- **V2 (B-C):**
  - **HIGH (B > C):** `[-1, +1, -1, 0]` (e.g., step H01.5: [3,3,2,7] → [2,4,1,7]).

**Unresolved Cases:**
- **V2 (B-C):** No evidence for EQUAL (B=C) or LOW (B < C) scenarios.
- **V3 (C-D):** No evidence for EQUAL (C=D) or HIGH (C > D) scenarios.

**Observations:** The trajectory confirms the rules for V1, V2 (HIGH), and V3 (LOW). Other comparison cases remain untested and require further evidence.
