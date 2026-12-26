---
name: state-prediction-q01-h02
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

**Observed Rules:**
- **K1 (R):** When both red cards are in the left half (positions 1–3), they are swapped.  
  *Evidence:* Trajectory H02 Step 1: `["R44","G72","R61",...]` → `["R61","G72","R44",...]` after pressing K1.

- **K2 (B):**  
  - *BOTH_RIGHT:* Moves the first blue card (position 4) to the front (position 1).  
    *Evidence:* Trajectory H02 Step 3: `["R61","G72","R44","B79","B12",...]` → `["B79","R61","G72","R44","B12",...]` after pressing K2.  
  - *SPLIT:* Swaps the two blue cards between halves.  
    *Evidence:* Trajectory H02 Step 4: `["B79","R61","G72","R44","B12",...]` → `["B12","R61","G72","R44","B79",...]` after pressing K2.

- **K3 (G):** When split (one green in left, one in right), the right green card is moved to the end (position 6), and the card in position 6 is moved to the right green’s original position.  
  *Evidence:* Trajectory H02 Step 2: `["R61","G72","R44","B79","G61","B12"]` → `["R61","G72","R44","B79","B12","G61"]` after pressing K3.

**Unresolved Cases:**  
- K3 behavior when both green cards are in the left or right halves (untested).  
- K1 behavior when red cards are split or both in the right half (untested).  

**Applicability:**  
Use the above rules for the observed cases. Avoid assumptions for untested scenarios.
