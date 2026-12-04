---
name: state-prediction-q02-h04
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Supported Rules:**
- **K2 (Green)**: When both green cards are in the **right half** (positions 4–6), pressing K2 **moves the second green card (position 5)** to the **front** (position 1) and the first green card (position 4) to **position 5**.  
  *(Observed in H04 step 1: [G65, G44] → [G44, G65] after K2.)*

- **K3 (Red)**: When red cards are **split** (one in left half, one in right half), pressing K3 **moves the red card in the left half to the front** (position 1) and **swaps the green card in position 1 with the red card in the right half**.  
  *(Observed in H04 steps 2 and 5: [R20, R53] → [R53, R20] after K3, with G65/G44 swapped.)*

- **K1 (Blue)**: When blue cards are **split** (one in left half, one in right half), pressing K1 **moves the blue card in the left half to position 3** and **swaps the card in position 3 with the blue card in the right half**.  
  *(Observed in H04 steps 3 and 4: [B60, B58] → [B60, B58] after K1, with R20/B58 swapped.)*

**Applicability:**
- These rules apply when the inspected color’s cards are in **BOTH_RIGHT** or **SPLIT** states. **BOTH_LEFT** cases are untested in this trajectory.

**Unresolved Cases:**
- **K2 (Green)**: Effects when green cards are **SPLIT** or **BOTH_LEFT** are untested.  
- **K1 (Blue)**: Effects when blue cards are **BOTH_RIGHT** are untested.  
- **K3 (Red)**: Effects when red cards are **BOTH_LEFT** or **BOTH_RIGHT** are untested.  

**Evidence from H04:**  
- K2’s action on green cards in **BOTH_RIGHT** (H04 step 1).  
- K3’s action on split red cards (H04 steps 2, 5).  
- K1’s action on split blue cards (H04 steps 3, 4).  

**Note:** This skill is provisional and based on limited observations. Further testing is needed to confirm consistency across all states.
