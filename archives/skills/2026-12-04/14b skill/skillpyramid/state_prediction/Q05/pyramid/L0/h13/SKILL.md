---
name: state-prediction-q05-h13
description: |
  Provisional Skill for Instance Q05
---

### Provisional Skill for Instance Q05

**Observed Rules:**

1. **K1 (B) - Split B Cards:**
   - When the two B cards are split (one in positions 1–3, one in 4–6), pressing **K1** swaps the **first card** with the **second B card** (in the right half) and the **last card** with the **first B card** (in the left half).  
   - *Evidence:* Step 3 of trajectory H13. Before: `[R96, G95, B70, R18, G14, B58]` → After: `[G95, B70, R18, G14, B58, R96]`.

2. **K2 (R) - BOTH_RIGHT R Cards:**
   - When the two R cards are both in the right half (positions 4–6), pressing **K2** swaps the **two B cards** in the left half (positions 1–3).  
   - *Evidence:* Step 6 of trajectory H13. Before: `[G14, B58, G95, B70, R18, R96]` → After: `[G14, B70, G95, B58, R18, R96]`.

3. **K3 (G) - Split G Cards:**
   - When the two G cards are split (one in positions 1–3, one in 4–6), pressing **K3** moves the **card at position 5** to the front and the **first card** to position 2.  
   - *Evidence:* Steps 1, 4, and 5 of trajectory H13. Example: Before `[G14, B70, R18, G95, R96, B58]` → After `[R96, G14, B70, R18, G95, B58]`.

**Unresolved Cases:**
- **K3 (G) - BOTH_LEFT or BOTH_RIGHT:** No evidence in this trajectory. The behavior of K3 when both G cards are in the same half is untested.
- **K1 (B) - BOTH_LEFT or BOTH_RIGHT:** No evidence for these configurations.
- **K2 (R) - Split or BOTH_LEFT:** Only the `BOTH_RIGHT` case is confirmed.

**Conclusion:**  
The observed rules apply to the tested configurations in trajectory H13. These actions were critical in achieving the goal. Untested scenarios (e.g., K3 with both G cards in the same half) require further exploration.
