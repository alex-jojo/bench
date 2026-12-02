---
name: state-prediction-tk02-h14
description: |
  The skill derived from the trajectory is that each valve's effect is determined by the comparison between the two tanks it controls. For **V1**, when **A > B** (HIGH), **A decreases by 1**; when **A = B** or **A < B** (EQUAL or LOW), **A increases by 1**. For **V2**, when **B > C** (HIGH), **B decreases by 1**. For **V3**, when **C < D** (LOW), **C decreases by 1**.
---

The skill derived from the trajectory is that each valve's effect is determined by the comparison between the two tanks it controls. For **V1**, when **A > B** (HIGH), **A decreases by 1**; when **A = B** or **A < B** (EQUAL or LOW), **A increases by 1**. For **V2**, when **B > C** (HIGH), **B decreases by 1**. For **V3**, when **C < D** (LOW), **C decreases by 1**.  

**Supported Rules**:  
- **V1**:  
  - HIGH (A > B): A → -1, B → 0.  
  - EQUAL/LOW (A = B or A < B): A → +1, B → 0.  
- **V2**:  
  - HIGH (B > C): B → -1, C → 0.  
- **V3**:  
  - LOW (C < D): C → -1, D → 0.  

**Unresolved Cases**:  
- **V2** effects for **EQUAL** (B = C) or **LOW** (B < C) are not observed in the trajectory.  
- **V1** effects for **LOW** (A < B) are confirmed, but **V2** and **V3** have no data for other comparison cases.  

The trajectory confirms consistent behavior for V1 and V3, but V2’s rules for non-HIGH comparisons remain unverified.
