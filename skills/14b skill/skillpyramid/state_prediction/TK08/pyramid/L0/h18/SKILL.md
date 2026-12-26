---
name: state-prediction-tk08-h18
description: |
  Skill: Valve Action Rules from Observed Transitions
---

### Skill: Valve Action Rules from Observed Transitions

**Supported Rules:**
- **V1 (A-B):**
  - **EQUAL (A=B):** `[+1, -1, -1, 0]` (e.g., H18 step 1: A↑1, B↓1, C↓1).
  - **HIGH (A>B):** `[0, +1, 0, 0]` (e.g., H18 step 2: B↑1).
  - **LOW (A<B):** `[0, -1, 0, +1]` (e.g., H18 step 5: B↓1, D↑1).

- **V2 (B-C):**
  - **HIGH (B>C):** `[-1, +1, -1, 0]` (e.g., H18 step 4: A↓1, B↑1, C↓1).

- **V3 (C-D):**
  - **LOW (C<D):** `[-1, 0, 0, +1]` (e.g., H18 step 6: C↓1, D↑1).

**Unresolved Cases:**
- **V2 (B-C):** EQUAL (B=C) and LOW (B<C) cases are untested.
- **V3 (C-D):** EQUAL (C=D) and HIGH (C>D) cases are untested.

**Observations from H18:**
- The transitions confirm the above rules for V1, V2 (HIGH), and V3 (LOW).
- No evidence contradicts these rules within the trajectory.
- Unobserved scenarios (e.g., V2 on EQUAL/LOW, V3 on EQUAL/HIGH) remain hypothetical and require further testing.

**Limitation:**
- A single trajectory cannot confirm universal rules; alternative explanations for untested cases exist.
