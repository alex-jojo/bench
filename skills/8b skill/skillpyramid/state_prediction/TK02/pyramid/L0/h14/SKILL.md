---
name: state-prediction-tk02-h14
description: |
  Skill: Valve Behavior Based on Tank Comparison
---

### Skill: Valve Behavior Based on Tank Comparison

**Rules for V1 (A-B):**  
- **HIGH (A > B):** A decreases by 1, B remains unchanged.  
- **EQUAL (A = B):** A increases by 1, B remains unchanged.  
- **LOW (A < B):** A increases by 1, B remains unchanged.  

**Rules for V2 (B-C):**  
- **HIGH (B > C):** B decreases by 1, C remains unchanged.  
- **EQUAL (B = C):** **Untested** (no observed cases).  
- **LOW (B < C):** **Untested** (no observed cases).  

**Rules for V3 (C-D):**  
- **LOW (C < D):** C decreases by 1, D remains unchanged.  
- **EQUAL (C = D):** **Untested** (no observed cases).  
- **HIGH (C > D):** **Untested** (no observed cases).  

**Observations:**  
- The trajectory confirms V1 and V3 behavior for HIGH/EQUAL/LOW comparisons.  
- V2 behavior is only validated for **HIGH (B > C)**.  
- **Unresolved cases:** EQUAL and LOW comparisons for V2 and V3 lack evidence.  
- **Inconsistency in Step 6:** Opening V2 while B=3 and C=1 (B > C) resulted in B unchanged, conflicting with inferred rules. This may indicate data errors or untested edge cases.  

**Applicability:**  
- Use the established rules for V1 and V3.  
- For V2, apply the HIGH rule when B > C.  
- Avoid predictions for untested scenarios (EQUAL/LOW for V2 and V3).  

**Note:** The reward of 0 (budget exhaustion) does not affect the inferred rules but highlights the need for efficient valve usage.
