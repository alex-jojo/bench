---
name: state-prediction-tk05-h15
description: |
  Skill: V3 LOW → B-1, C+1, D+1
---

### Skill: V3 LOW → B-1, C+1, D+1

**Supported Rule:**  
When valve **V3** is opened and **C < D** (LOW comparison), the following changes occur simultaneously:  
- **B decreases by 1**  
- **C increases by 1**  
- **D increases by 1**  

**Evidence:**  
- Observed in steps **3,4,5,8** of trajectory **H15**.  
- In all cases, **C < D** before opening V3, and the four-tank changes matched **B-1, C+1, D+1**.  

**Untested Possibilities:**  
- Other comparison states for **V3** (HIGH or EQUAL) are not observed in this trajectory.  
- Effects of **V1** and **V2** under different comparisons remain unresolved due to inconsistent or insufficient data (e.g., V1's D+1 in step 1 vs. no change in step 7).  

**Applicability:**  
This rule applies to **V3** when **C < D**. Other valve behaviors require further evidence to confirm.
