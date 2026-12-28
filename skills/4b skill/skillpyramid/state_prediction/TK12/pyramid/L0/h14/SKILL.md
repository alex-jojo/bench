---
name: state-prediction-tk12-h14
description: |
  **Skill Output:**
---

**Skill Output:**

Based on the trajectory, the following rules are supported:

1. **V1 (A/B):**
   - **EQUAL (A = B):** Delta = `[-1, 0, 0, 0]` (A decreases by 1, others unchanged).
   - **LOW (A < B):** Delta = `[-1, 0, +1, 0]` (A decreases by 1, C increases by 1).

2. **V2 (B/C):**
   - **LOW (B < C):** Delta = `[0, 0, +1, -1]` (C increases by 1, D decreases by 1).

3. **V3 (C/D):**
   - **HIGH (C > D):** Delta = `[0, +1, -1, 0]` (B increases by 1, C decreases by 1).

**Unresolved Cases:**
- **V1:** When A > B (HIGH), delta is unknown.
- **V2:** When B > C (HIGH) or B = C (EQUAL), delta is unknown.
- **V3:** When C = D (EQUAL) or C < D (LOW), delta is unknown.

**Evidence:**
- Trajectory ID: H14.
- Steps: V1 (EQUAL), V3 (HIGH), V1 (LOW), V1 (LOW), V2 (LOW), V1 (LOW), V2 (LOW).

**Notes:**
- The rules are derived from observed steps, but untested cases (e.g., HIGH for V1/V2/V3) remain unresolved. No general rules can be inferred from a single example.
