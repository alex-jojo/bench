---
name: state-prediction-q02-h11
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Observed Rules:**
- **K1 (Blue):** When both Blue cards are in the right half (positions 4–6), pressing K1 swaps the Blue cards with the cards in positions 3 and 5.  
  - *Evidence:* In trajectory H11, initial step: Blue cards at positions 4 (B38) and 6 (B10) → after K1, Blue cards at positions 3 (B38) and 5 (B10).  

- **K3 (Red):** When both Red cards are in the left half (positions 1–3), pressing K3 rotates the first three positions left by one.  
  - *Evidence:* In trajectory H11, step 2: Red cards at positions 1 (R17) and 2 (R88) → after K3, positions 2 (R17) and 3 (R88), with B38 moved to position 1. Step 3: Red cards at positions 2 (R17) and 3 (R88) → after K3, positions 1 (R88), 2 (B38), and 3 (R17).  

- **K2 (Green):** When both Green cards are in the right half (positions 4–6), pressing K2 swaps the cards in positions 1 and 5.  
  - *Evidence:* In trajectory H11, step 4: Green cards at positions 4 (G76) and 6 (G26) → after K2, position 1 (B10) swaps with position 5 (B10), and position 5 becomes G76.  

**Applicability:**  
- These rules apply to the observed cases where the color cards are in the same half (BOTH_LEFT or BOTH_RIGHT).  
- The trajectory does not test cases where the color cards are split (SPLIT), so their effects remain unresolved.  

**Unresolved Cases:**  
- Effects of K1, K2, or K3 when the inspected color cards are in split positions (one in left half, one in right half).  
- Whether the rules generalize beyond the specific configurations in H11.  

**Cited Trajectory:**  
- H11: Observed transitions confirm the above rules for K1, K2, and K3 in the tested scenarios.
