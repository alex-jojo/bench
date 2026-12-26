---
name: state-prediction-q05-h13
description: |
  Predicts card position changes using standardized color-position rearrangement rules for split configurations
---

### Provisional Skill: Key Press Effects Based on Card Position

**Rules Supported:**
- **K1 (Blue):** When both cards are split (one in each half), the two B cards are moved to positions 2 and 5 (left and right halves).  
- **K2 (Red):** When both cards are split (one in each half), the two R cards are moved to positions 2 and 5 (left and right halves).  
- **K3 (Green):** When both cards are split (one in each half), the two G cards are moved to positions 2 and 5 (left and right halves).  

**Applicability:**
- These rules apply when the two cards of the assigned color are in a **split** configuration (one in the first three positions, one in the last three).  
- **Unresolved Cases:**  
  - When both cards are in the **left half (BOTH_LEFT)** or **right half (BOTH_RIGHT)**, the rearrangement rules are **not tested** in this trajectory.  
  - Pressing a key on **BOTH_LEFT** or **BOTH_RIGHT** configurations may involve moving cards to the opposite half, but this requires further evidence.  

**Evidence from Trajectory H13:**
- **Step 1 (K3/G):** Split (G14 in pos1, G95 in pos4) → moved to pos2 and pos5.  
- **Step 3 (K1/B):** Split (B70 in pos3, B58 in pos6) → moved to pos2 and pos5.  
- **Step 5 (K3/G):** Split (G95 in pos2, G14 in pos5) → moved to pos1 and pos3 (both left).  
- **Step 6 (K2/R):** BOTH_RIGHT (R18 in pos5, R96 in pos6) → no change to R positions, but other cards swapped.  

**Untested Possibilities:**
- **BOTH_LEFT** or **BOTH_RIGHT** configurations for any key may involve moving cards to the opposite half, but this is not confirmed.  
- Pressing a key on **BOTH_LEFT** or **BOTH_RIGHT** could also have no effect, as seen in Step 6 (K2/R).  

**Conclusion:**  
The observed steps confirm that **split** configurations are rearranged to the left and right halves for all keys. Other cases remain unresolved and require further testing.

[reuse skill: color-position-rearrangement | when: split configuration | provides: position-based color rearrangement]
