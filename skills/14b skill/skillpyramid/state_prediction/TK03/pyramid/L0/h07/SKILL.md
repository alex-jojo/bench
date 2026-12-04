---
name: state-prediction-tk03-h07
description: |
  Provisional Skill for Valve Operations
---

### Provisional Skill for Valve Operations

**Supported Rules:**
1. **V1 (A-B):**  
   - If **A > B (HIGH)**, opening **V1** increases **A by 1** and leaves **B unchanged**.  
   - *Evidence:* Trajectory H07, steps 1 and 5 (before: [9,8,8,2] → [10,8,8,2]; before: [9,8,6,3] → [10,8,6,3]).

2. **V3 (C-D):**  
   - If **C > D (HIGH)**, opening **V3** decreases **C by 1** and leaves **D unchanged**.  
   - *Evidence:* Trajectory H07, step 4 (before: [9,8,7,3] → [9,8,6,3]).

3. **V2 (B-C):**  
   - If **B = C (EQUAL)**, opening **V2** decreases **C by 1** and leaves **B unchanged**.  
   - *Evidence:* Trajectory H07, step 2 (before: [10,8,8,2] → [9,8,7,2]).

**Unresolved Cases:**
- **V2 (B-C):** Effects when **B > C (HIGH)** or **B < C (LOW)** are untested in this trajectory. For example, step 6 (before: [10,8,6,3] → [10,8,6,4]) shows **D increasing** during V2 operation, which contradicts the expected effect of V2 (B-C only). This inconsistency may indicate a data error or unobserved rule.

**Applicability:**  
The rules apply to the observed comparisons and valve actions in H07. Unresolved cases (e.g., V2 in HIGH/LOW states) require further testing.
