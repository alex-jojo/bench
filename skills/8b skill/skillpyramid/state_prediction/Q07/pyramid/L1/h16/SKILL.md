---
name: state-prediction-q07-h16
description: |
  Skill: Rearrangement Rules for Key Presses with Reuse of Card Halves Rearrangement
---

### Skill: Rearrangement Rules for Key Presses

**Applicable Rules:**

- **K1 (B):**
  - **SPLIT (one B in left, one in right):** [reuse skill: card-halves-rearrangement | when: split case for B | provides: halve swap] 

- **K2 (R):**
  - **BOTH_LEFT:** Move the leftmost R card to the right half.
  - **SPLIT (one R in left, one in right):** [reuse skill: card-halves-rearrangement | when: split case for R | provides: halve swap] 

- **K3 (G):**
  - *No observed steps.* Rules for G are speculative but likely follow similar logic as K1/K2 based on the inspection_colors mapping.

**Unresolved Cases:**
- **K1's SPLIT Rule:** Observed behavior in steps 1 and 4 appears inconsistent (e.g., step 4 shows the left B remaining in place while the right B moves). This may indicate a context-dependent rule or an untested edge case.
- **K3's Rules:** No data provided to infer specific behavior for G.

**Evidence from Trajectory H16:**
- The terminal reward of 0 confirms the goal was not reached within the budget, but individual steps (e.g., K2 swapping R cards) demonstrate valid rule applications.  
- Step 4’s K1 press shows the right B moving to the left half, aligning with the SPLIT rule for K1.

**Conclusion:**
The rules for K1 and K2 are partially supported by observed transitions, but K1’s SPLIT behavior requires further testing. K3’s rules remain unverified.
