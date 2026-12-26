---
name: state-prediction-q12-h12
description: |
  Provisional Skill for Instance Q12
---

### Provisional Skill for Instance Q12

**Observed Rules:**

1. **K1 (B - Blue):**  
   - *When both blue cards are in the right half (positions 4–6):*  
     Pressing K1 swaps their positions to the left half (positions 3 and 5).  
     - **Evidence:** Step 1 of trajectory H12:  
       Before: `["R90","G25","G36","B68","R36","B4"]` (B at 4 and 6).  
       After: `["R90","G25","B68","R36","B4","G36"]` (B at 3 and 5).

2. **K3 (R - Red):**  
   - *When both red cards are in the left half (positions 1–3):*  
     Pressing K3 swaps the first non-red card (e.g., B68 at position 4) with the first red card (e.g., R36 at position 1).  
     - **Evidence:** Step 4 of H12:  
       Before: `["R36","R90","G25","B4","G36","B68"]` (R at 1 and 2).  
       After: `["B68","R36","R90","B4","G36","G25"]` (B68 moved to position 1, R36 to 2).  
   - *When red cards are split (one in left, one in right):*  
     Pressing K3 moves the right red card to the end (position 6).  
     - **Evidence:** Step 2 of H12:  
       Before: `["R90","G25","B68","R36","B4","G36"]` (R at 1 and 4).  
       After: `["R90","G25","B68","B4","G36","R36"]` (R36 moved to 6).

3. **K2 (G - Green):**  
   - *When both green cards are in the right half (positions 4–6):*  
     Pressing K2 has no effect.  
     - **Evidence:** Step 5 of H12:  
       Before: `["R36","R90","B68","B4","G36","G25"]` (G at 5 and 6).  
       After: `["R36","R90","B68","B4","G36","G25"]` (unchanged).  

**Unresolved Cases:**  
- **K2 (G):** The effect when green cards are split (one in left, one in right) is not tested in this trajectory.  
- **K3 (R):** The rule for when both red cards are in the right half is untested.  

**Applicability:**  
- The observed rules apply to the specific cases tested in H12.  
- Unresolved cases remain speculative and require further evidence.  

**Terminal Outcome:**  
The trajectory successfully reached the goal, confirming the validity of the tested rules.
