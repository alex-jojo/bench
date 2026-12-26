---
name: state-prediction-q02-h07
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Supported Rules:**

- **K1 (B) - SPLIT**: When the two blue cards are in different halves (one in positions 1-3, the other in 4-6), the blue card from the right half moves to position 1, and the blue card from the left half moves to position 2. The rest of the queue shifts right.  
  *Observed in H07 step 1: Initial blues at positions 1 and 4 → after K1, blues at 1 and 2.*

- **K2 (G) - BOTH_RIGHT**: When both green cards are in the right half (positions 4-6), they swap positions, with the green card in position 5 moving to the front (position 1), and the green card in position 4 moving to position 5.  
  *Observed in H07 step 2: Initial greens at positions 4 and 5 → after K2, greens at 1 and 5.*

- **K2 (G) - SPLIT**: When one green is in the left half (positions 1-3) and the other in the right (positions 4-6), the green card from the right half moves to position 3.  
  *Observed in H07 step 4: Initial greens at positions 1 and 6 → after K2, green at position 3.*

- **K2 (G) - BOTH_LEFT**: When both green cards are in the left half (positions 1-3), pressing K2 has no effect.  
  *Observed in H07 step 5: Initial greens at positions 1 and 3 → after K2, queue unchanged.*

**Unresolved Cases:**
- **K1 (B) - BOTH_LEFT**: Only one observed case (H07 step 3) where the blue card from position 2 moved to position 5. No further data to confirm if this is a general rule or a one-time effect.
- **K1 (B) - BOTH_RIGHT**: Not observed in the trajectory; behavior unknown.

**Applicability:**  
Use the above rules for K1 and K2 based on the color distribution in the queue. For K1, prioritize checking if the two blue cards are split or both in the left half. For K2, check if greens are split, both in the right, or both in the left. Apply the corresponding rearrangement. Unresolved cases (K1-BOTH_RIGHT, K1-BOTH_LEFT beyond one example) should be treated cautiously or avoided unless further data is available.
