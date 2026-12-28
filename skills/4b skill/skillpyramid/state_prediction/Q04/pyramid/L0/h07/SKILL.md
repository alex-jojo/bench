---
name: state-prediction-q04-h07
description: |
  **Skill Output:**
---

**Skill Output:**  
The supported rules for the instance are:  
- **K1 (R) with BOTH_RIGHT**: Swap the two green cards (G25 and G99) when both red cards are in positions 4–6. Observed in trajectory H07 steps 1 and 3.  
- **K3 (B) with BOTH_LEFT**: Swap the first blue card (B59) with the first element (G25) when both blue cards are in positions 1–3. Observed in trajectory H07 step 2.  
- **K2 (G) with SPLIT**: No change to the queue when the two green cards are split (one in each half). Observed in trajectories H07 steps 4, 6, and 7.  

**Unresolved Cases:**  
- **K1 (R) with SPLIT**: No evidence in the trajectories.  
- **K2 (G) with BOTH_LEFT/BOTH_RIGHT**: No observed behavior.  
- **K3 (B) with BOTH_RIGHT/SPLIT**: No observed behavior.  

**Applicability:**  
- The rules are derived from the provided trajectories, where specific key presses and card positions led to consistent outcomes.  
- Unresolved cases remain due to insufficient evidence in the recorded steps.  

**Terminal Outcome:**  
The goal was achieved within the budget (reward=1), confirming that the rules applied in the steps led to the correct final queue.
