---
name: state-prediction-tk08-h19
description: |
  Skill: Valve Action Patterns from Trajectory H19
---

### Skill: Valve Action Patterns from Trajectory H19

**Observed Rules:**
- **V3 (C-D):**  
  - **LOW (C < D):** Decrease A by 1, decrease C by 1 (if possible), increase D by 1.  
    *Evidence:* Steps 1, 4 (consistent), Step 6 (C=0, so C change=0).  
- **V2 (B-C):**  
  - **HIGH (B > C):** Decrease A by 1, increase B by 1, decrease C by 1 (if possible).  
    *Evidence:* Step 2 (C=2 → 1), Step 5 (C=0, so C change=0).  
- **V1 (A-B):**  
  - **LOW (A < B):** Decrease B by 1, increase D by 1.  
    *Evidence:* Step 3 (B=7 → 6, D=8 → 9).  

**Unresolved Cases:**  
- V3’s LOW case may vary if C=0 (Step 6), but no evidence confirms this is a general rule.  
- V2’s HIGH case may differ when C=0 (Step 5), but no counterexamples exist.  

**Applicability:**  
These rules apply to the observed trajectory. Other scenarios (e.g., EQUAL comparisons, C=0 in V2’s HIGH case) remain untested.  

**Trajectory IDs:** H19 (Steps 1-7).
