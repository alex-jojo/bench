---
name: state-prediction-tk12-h16
description: |
  **Skill Output:**
---

**Skill Output:**

The trajectory H16 establishes the following rules for valve **V1** based on the comparison between tanks A and B:

- **Comparison: HIGH (A > B)**  
  Delta: `[-1, 0, +1, -1]`  
  Applied to all four tanks when V1 is opened after A > B (e.g., [5,3,10,2] → [4,3,11,1]).

- **Comparison: EQUAL (A = B)**  
  Delta: `[-1, 0, 0, 0]`  
  Applied when A = B (e.g., [3,3,12,0] → [2,3,12,0]).

- **Comparison: LOW (A < B)**  
  Delta: `[-1, 0, +1, 0]`  
  Applied when A < B (e.g., [2,3,12,0] → [1,3,13,0]).

**Unverified Cases:**  
- **Valves V2 and V3** are not tested in this trajectory. Their rules remain unknown.  
- The delta for V1 in **EQUAL** cases could theoretically vary if other trajectories exist, but the current evidence confirms the derived rule.  

**Supported Rules:**  
- V1’s delta is strictly determined by the comparison of A and B, with no exceptions in the provided data.  
- All updates are applied simultaneously, and negative values are clamped to zero.  

**Resolutions:**  
- The trajectory confirms V1’s behavior under all three comparison cases.  
- No contradictions in the derived rules.  

**Trajectory ID:** H16  
**Observations:**  
- Steps 1–4 demonstrate consistent delta application for V1 based on A/B comparisons.  
- The final state [1,3,13,0] aligns with the delta rules for LOW comparison.
