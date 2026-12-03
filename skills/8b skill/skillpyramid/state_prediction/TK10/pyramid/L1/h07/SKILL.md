---
name: state-prediction-tk10-h07
description: |
  Skill: Valve Action Effects Based on Comparison using shared adjustment logic
---

### Skill: Valve Action Effects Based on Comparison

**Rules:**  
[reuse skill: tank-comparison-adjustment | when: valve action | provides: tank level adjustments]

**Applicability:**  
- **V1** and **V2** effects are derived from trajectory H07.  
- **V2**'s impact on **D** (despite being assigned to B and C) is inferred from observed changes in D during V2 openings.  
- **V3** is not tested in this trajectory but follows logical symmetry.  

**Example:**  
In trajectory H07, opening **V2** when **B < C** (e.g., step 1: B=7, C=8) caused **D** to increase by 1, despite V2 being connected to B and C. This inconsistency highlights the need for verification.  

**Citation:** Trajectory H07 demonstrates V1's effect on B and V2's indirect influence on D.
