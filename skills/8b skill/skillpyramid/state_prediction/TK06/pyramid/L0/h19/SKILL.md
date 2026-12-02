---
name: state-prediction-tk06-h19
description: |
  Skill: Valve Action Rules and Uncertainties
---

### Skill: Valve Action Rules and Uncertainties

**Supported Rules:**
- **V1 (A & B):**  
  - If **A < B** (LOW), open V1 to **decrease A by 1** and **leave B unchanged**.  
  - Example: Trajectory H19, Step 2 (before [6,9,7,7] → after [5,9,7,7]).

- **V2 (B & C):**  
  - If **B > C** (HIGH), open V2 to **increase C by 1** and **leave B unchanged**.  
  - Example: Trajectory H19, Step 3 (before [5,9,7,7] → after [5,9,8,6]).

- **V3 (C & D):**  
  - If **C > D** (HIGH), open V3 to **decrease C by 1** and **increase D by 1**.  
  - Example: Trajectory H19, Step 1 (before [6,8,8,6] → after [6,9,7,7]).

**Unresolved Cases:**
- **EQUAL Comparisons:**  
  - For V3, when **C = D** (e.g., Trajectory H19, Step 7: before [3,10,7,7]), the observed outcome shows **A increases by 1**, which contradicts the expected behavior (no change for connected tanks). This suggests either an error in the data or an untested rule.  
  - **Evidence Rules Out:** Valves do not affect non-connected tanks. The anomaly in Step 7 may be a data inconsistency or an unaccounted side effect.  

**Applicability:**  
These rules apply when the comparison between connected tanks is **HIGH** or **LOW**. **EQUAL** cases remain unverified and require further testing.  

**Key Takeaway:**  
The trajectory demonstrates consistent patterns for HIGH comparisons but highlights unresolved behavior for EQUAL cases, emphasizing the need for additional validation.
