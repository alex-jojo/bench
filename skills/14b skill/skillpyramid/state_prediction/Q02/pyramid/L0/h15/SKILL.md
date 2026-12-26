---
name: state-prediction-q02-h15
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Supported Rules:**
- **K1 (B inspection)**: When both B cards are in positions 1–3 (**BOTH_LEFT**), swap positions 2 and 5.  
  - Observed in steps:  
    - Before: `["B13","R93","B64","G99","G23","R98"]` → After: `["B13","G99","B64","R98","R93","G23"]` (Trajectory H15, step 5).  
    - Confirmed in earlier step: `["B13","G23","B64","G99","R93","R98"]` → `["B13","R93","B64","G99","G23","R98"]` (Trajectory H15, step 3).  

- **K2 (G inspection)**: When G cards are split (one in 1–3, one in 4–6), swap positions 3 and 6.  
  - Observed in step:  
    - Before: `["B13","G23","R98","B64","G99","R93"]` → After: `["B13","G23","B64","G99","R93","R98"]` (Trajectory H15, step 2).  

- **K3 (R inspection)**: When R cards are split (one in 1–3, one in 4–6), swap positions 4 and 5.  
  - Observed in step:  
    - Before: `["B13","G23","R98","B64","G99","R93"]` → After: `["B13","G23","R98","G99","R93","B64"]` (Trajectory H15, step 1).  

**Unresolved Case:**  
- **K3 (R inspection)**: The second observed split (R cards in positions 2 and 5) does not align with the above rule (Trajectory H15, step 4). This may indicate either:  
  - A different rule for K3 when R cards are in positions 2 and 5 (not yet observed), or  
  - A misclassification of the branch (e.g., "SPLIT" might require stricter criteria).  

**Applicability:**  
- Use the confirmed rules for K1 and K2. For K3, apply the swap of positions 4 and 5 when R cards are split (as observed in step 1), but note the discrepancy in step 4 requires further validation.  

**Citations:**  
- Trajectory H15, steps 1–6.
