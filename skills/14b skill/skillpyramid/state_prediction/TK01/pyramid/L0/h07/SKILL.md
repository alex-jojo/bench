---
name: state-prediction-tk01-h07
description: |
  Skill: Valve Behavior Based on Tank Comparisons
---

### Skill: Valve Behavior Based on Tank Comparisons

**Supported Rules:**
1. **V1 (A-B):**
   - **LOW (A < B):** A decreases by 1, B increases by 1 (Observed in steps 4 and 6 of H07).
   - **EQUAL (A = B):** B increases by 1, A remains unchanged (Observed in step 2 of H07).

2. **V2 (B-C):**
   - **EQUAL (B = C):** C increases by 1, B remains unchanged (Observed in steps 1 and 3 of H07).

3. **V3 (C-D):**
   - **HIGH (C > D):** C increases by 1, D remains unchanged (Observed in step 5 of H07).

**Unresolved Cases:**
- **V1 (A-B):** No evidence for **HIGH (A > B)** behavior.
- **V2 (B-C):** No evidence for **LOW (B < C)** or **HIGH (B > C)** behavior.
- **V3 (C-D):** No evidence for **EQUAL (C = D)** behavior.

**Applicability:**  
This skill applies to scenarios where valve actions are triggered by specific tank comparisons (LOW, EQUAL, HIGH). The observed rules are derived from H07's trajectory, but untested cases (e.g., V1 when A > B) remain unresolved. Future tasks should validate these rules or explore untested conditions.
