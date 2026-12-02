---
name: state-prediction-q01-h04
description: |
  **Skill for Q01:**
---

**Skill for Q01:**

- **K1 (R):**  
  - *BOTH_LEFT:* Swap the two R cards.  
    *(Observed in H04 steps 2 and 6: R70/R86 swapped when both in positions 1–3.)*  
  - *SPLIT:* Move the right R card to the front and the left R card to the right half.  
    *(Observed in H04 steps 4 and 5: R70 (right) moved to front, R86 (left) moved to position 4.)*  
  - *BOTH_RIGHT:* Unobserved.  

- **K2 (B):**  
  - *BOTH_RIGHT:* Move the first B card to the front.  
    *(Observed in H04 step 3: B97 (position 4) moved to front when both B cards were in positions 4–6.)*  
  - *SPLIT:* Swap the two B cards.  
    *(Observed in H04 steps 7 and 8: B97 and B30 swapped when split across halves.)*  
  - *BOTH_LEFT:* Unobserved.  

- **K3 (G):**  
  - *BOTH_LEFT:* Split the two G cards, moving one to the front and the other to the end.  
    *(Observed in H04 step 1: G29 (position 2) moved to front, G93 (position 1) moved to end.)*  
  - *BOTH_RIGHT:* Swap the two G cards.  
    *(Observed in H04 step 8: G29 and G93 swapped when both in positions 4–6.)*  
  - *SPLIT:* Unobserved.  

**Unresolved Cases:**  
- Effects of K1 when both R cards are in the right half.  
- Effects of K2 when both B cards are in the left half.  
- Effects of K3 when the two G cards are split.  

**Terminal Outcome:**  
The trajectory ended without reaching the goal (reward 0), but the observed steps confirm the rules above. Unobserved cases remain untested.
