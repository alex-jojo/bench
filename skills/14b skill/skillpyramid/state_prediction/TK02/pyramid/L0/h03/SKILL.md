---
name: state-prediction-tk02-h03
description: |
  Skill: Valve Operation Based on Tank Comparisons
---

### Skill: Valve Operation Based on Tank Comparisons

**Observed Rules:**
- **V2 (B and C):**
  - **LOW (B < C):** Decrease A by 1, increase B by 1, increase D by 1.  
    *Evidence from steps 1 and 2 (trajectory H03).*
  - **HIGH (B > C):** Decrease A by 1.  
    *Evidence from step 6 (trajectory H03).*

- **V1 (A and B):**
  - **LOW (A < B):** Increase A by 1.  
    *Evidence from step 3 (trajectory H03).*

- **V3 (C and D):**
  - **LOW (C < D):** Decrease A by 1 and C by 1.  
    *Evidence from steps 4 and 5 (trajectory H03).*

**Untested Cases:**
- **EQUAL comparisons** (e.g., B = C for V2) and **HIGH comparisons** for V1/V3 are not observed in this trajectory.  
- **Other valve-comparison combinations** (e.g., V1 with HIGH, V3 with HIGH) remain untested.

**Applicability:**  
Apply the observed rules for the specific comparison state of the valve's connected tanks. For untested cases, avoid assumptions.  

**Trajectory ID:** H03  
**Observations:** Confirmed changes for V2 (LOW/HIGH), V1 (LOW), V3 (LOW).
