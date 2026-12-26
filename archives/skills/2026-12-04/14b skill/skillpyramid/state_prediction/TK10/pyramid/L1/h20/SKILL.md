---
name: state-prediction-tk10-h20
description: |
  Provisional Skill for Valve Actions with Delegated Comparison Logic
---

### Provisional Skill for Valve Actions with Delegated Comparison Logic

**Established Rules:**

1. **V1 (A-B):**
   - **HIGH (A > B):** A increases by 1, C decreases by 1, D increases by 1.  
     *Observed in steps 2 and 3 of trajectory H20.*
   - **EQUAL (A = B) and LOW (A < B):** No evidence; untested.

2. **V2 (B-C):**
   - **EQUAL (B = C):** B decreases by 1, C increases by 1.  
     *Observed in step 1 of trajectory H20.*
   - **HIGH (B > C):** A increases by 1, B decreases by 1, D decreases by 1.  
     *Observed in step 7 of trajectory H20.*

3. **V3 (C-D):**
   - **LOW (C < D):** D decreases by 1.  
     *Observed in steps 4, 6, and 8 of trajectory H20.*
   - **EQUAL (C = D) and HIGH (C > D):** No evidence; untested.

**Unresolved Cases:**
- **V1-HIGH inconsistency:** Step 5 of H20 shows a deviation from the observed V1-HIGH pattern (no change to C or D). This may indicate an error in the trajectory or an unaccounted rule.
- **Untested comparisons:** V1 (EQUAL/LOW), V2 (LOW), and V3 (EQUAL/HIGH) have no observed data to confirm their effects.

**Application:**
- [reuse skill: tank-comparison-level-adjustment | when: valve action triggered | provides: tank level changes based on comparison state]
- Apply the established rules for tested cases.  
- Avoid assuming effects for untested comparisons (e.g., V1-Low, V2-Low, V3-EQUAL/HIGH).  
- Verify consistency in future tasks, especially for V1-HIGH.  

**Trajectory Reference:**  
- **H20:** Steps 1, 2, 3, 4, 6, 7, 8 confirm the above rules.  
- **Inconsistency:** Step 5 of H20 (V1-HIGH) deviates from the observed pattern.
