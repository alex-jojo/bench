---
name: state-prediction-q04-h17
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Supported Rules:**

1. **K1 (R color):**
   - **SPLIT (one R in left half, one in right):** Swaps the two R cards to positions 4 and 6.  
     *Observed in H17 step 1: R98 (pos 3) → pos 6; R21 (pos 5) → pos 4.*
   - **BOTH_RIGHT (both R cards in right half):** Swaps the first and last elements of the queue.  
     *Observed in H17 step 5: G40 (pos 1) ↔ B42 (pos 6).*

2. **K2 (G color):**
   - **BOTH_LEFT (both G cards in left half):** Swaps positions 2 and 4.  
     *Observed in H17 step 2: B58 (pos 2) ↔ R21 (pos 4).*

3. **K3 (B color):**
   - **BOTH_LEFT (both B cards in left half):** Swaps positions 1 and 2.  
     *Observed in H17 step 6: B42 (pos 1) ↔ B58 (pos 3) → but only positions 1 and 2 swapped.*
   - **SPLIT (one B in left, one in right):** Swaps positions 4 and 6.  
     *Observed in H17 step 4: B42 (pos 6) ↔ R21 (pos 4).*
   - **BOTH_RIGHT (both B cards in right half):** Unclear; no consistent rule identified.  
     *H17 step 3 shows a shift in middle elements but lacks sufficient data to confirm a pattern.*

**Unresolved Cases:**
- **K3 (B color) when BOTH_RIGHT:** No definitive rule established. The observed shift in H17 step 3 may involve a different mechanism (e.g., rotating positions 2–6), but this remains untested.

**Applicability:**
- Use the above rules for the tested scenarios. Avoid assuming rules for untested cases (e.g., K3 with BOTH_RIGHT).  

**Citations:**
- H17 steps 1, 2, 4, 5, 6 for observed effects.  
- No terminal reward achieved, but intermediate steps confirm partial rules.
