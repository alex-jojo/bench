---
name: state-prediction-q02-h02
description: |
  Skill:
---

### Skill:  
**Rule:** Pressing a key swaps the two cards of its assigned color.  
**Applicability:** This rule applies when both cards of the color are in the same half (positions 1–3 or 4–6) or split across halves. Pressing the key swaps their positions, potentially moving them to the opposite half or rearranging within the same half.  
**Unresolved Cases:** If both cards are in the same half, the swap may result in one card moving to the opposite half (e.g., green cards in the first step). If both cards are in the opposite half, the swap might not change their positions (e.g., step 4 for green).  
**Evidence:**  
- **Step 1 (K2/Green):** Swapped G78 (pos 1) and G50 (pos 2) to G78 (pos 1) and G50 (pos 6), suggesting a move to the right half.  
- **Step 6 (K3/Red):** Swapped R43 (pos 1) and R26 (pos 5), directly swapping positions.  
- **Step 3 (K1/Blue):** Swapped B24 (pos 3) and B89 (pos 5), aligning with the rule.  
**Limitation:** The rule does not fully explain all observed outcomes (e.g., step 4 for green), but it aligns with the terminal goal and majority of steps.  

**Citation:** Trajectory H02, steps 1–6.
