---
name: state-prediction-tk06-h05
description: |
  Skill: Valve Action Effects Based on Comparison Cases
---

### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules:**
- **V2 (B & C):**
  - **LOW (B < C):** Apply delta `[+1, 0, -1, -1]` (observed in H05 step 1: A↑, C↓, D↓).
  - **HIGH (B > C):** Apply delta `[0, 0, +1, -1]` (observed in H05 step 4: C↑, D↓).
- **V3 (C & D):**
  - **LOW (C < D):** Apply delta `[0, +1, 0, -1]` (observed in H05 step 3: B↑, D↓).
  - **HIGH (C > D):** Apply delta `[0, +1, -1, +1]` (observed in H05 step 2: B↑, C↓, D↑).

**Unresolved Cases:**
- **EQUAL (B = C for V2, C = D for V3):** No evidence from H05 steps. Delta vectors for these cases are unknown.

**Applicability:**
- Rules apply when the specified valve is opened and the comparison case matches the observed state (e.g., V2 for B vs. C, V3 for C vs. D).
- Changes to tanks not directly connected to the valve (e.g., A for V2, B for V3) are inferred from the observed deltas.

**Citations:**
- H05 step 1: `[9,5,8,7]` → `[10,5,7,6]` (V2, B < C).
- H05 step 2: `[10,5,7,6]` → `[10,6,6,7]` (V3, C > D).
- H05 step 3: `[10,6,6,7]` → `[10,7,6,6]` (V3, C < D).
- H05 step 4: `[10,7,6,6]` → `[10,7,7,5]` (V2, B > C).
