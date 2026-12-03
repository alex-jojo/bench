---
name: state-prediction-q11-h03
description: |
  Skill that delegates to color-position-swap for SPLIT cases, with unresolved K1/R behavior
---

### Skill:  
**Rule:** When the case is **SPLIT** (one card of the color in the left half, one in the right), press the key to trigger [reuse skill: color-position-swap | when: SPLIT | provides: right card movement to left half].  

**Applicability:**  
- **Supported by:** Trajectory `H03` steps 2 (K2/G) and 3 (K3/B).  
  - **Step 2:** SPLIT (G at positions 2 and 6) → G53 (right card) moves to position 4 (left half).  
  - **Step 3:** SPLIT (B at positions 3 and 6) → B55 (right card) moves to position 5 (left half).  
- **Untested possibility:** Step 1 (K1/R) shows a different behavior (left R moves to front, right R remains). This could indicate a special rule for K1 or an exception, but no further evidence is provided to confirm or refute it.  

**Unresolved Cases:**  
- **K1/R SPLIT case:** The observed behavior (left card moved to front) does not align with the general rule derived from K2/G and K3/B. This may suggest a unique rule for K1 or an inconsistency in the data.  
- **Generalization:** The rule applies to K2 and K3 but requires validation for K1.  

**Citation:**  
- Trajectory `H03` steps 2 and 3 demonstrate the rule for SPLIT case with K2 and K3. Step 1 remains untested for K1.
