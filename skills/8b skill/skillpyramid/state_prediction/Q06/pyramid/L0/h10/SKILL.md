---
name: state-prediction-q06-h10
description: |
  Skill: Rearrangement Rules for Key Presses in Instance Q06
---

### Skill: Rearrangement Rules for Key Presses in Instance Q06

#### **Supported Rules**
1. **K1 (G - Green)**  
   - **BOTH_LEFT**: Swaps the two green cards with the two rightmost cards in the queue.  
     - *Example*: In step 1, green cards were at positions 1 and 3 (BOTH_LEFT). The rightmost cards (positions 5 and 6: B10, R1) were replaced by green cards, and B84 (position 2) moved to the end.  
   - **SPLIT**: No action (untested).  
   - **BOTH_RIGHT**: Swaps the two green cards with the two leftmost cards.  

2. **K2 (B - Blue)**  
   - **BOTH_LEFT**: Moves the two blue cards to the right half of the queue.  
     - *Example*: In step 6, blue cards were at positions 2 and 3 (BOTH_LEFT). They were moved to positions 3 and 4.  
   - **BOTH_RIGHT**: Moves the two blue cards to the left half of the queue.  
     - *Example*: In step 2, blue cards were at positions 4 and 6 (BOTH_RIGHT). They were moved to positions 2 and 4.  
   - **SPLIT**: No action (untested).  

3. **K3 (R - Red)**  
   - **SPLIT**: Swaps the left red card with the right red card.  
     - *Example*: In step 3, red cards were at positions 3 and 5 (SPLIT). They were swapped to positions 4 and 6.  
   - **BOTH_RIGHT**: Swaps the two red cards.  
     - *Example*: In step 4, red cards were at positions 4 and 6 (BOTH_RIGHT). They were swapped to positions 6 and 5.  

#### **Unresolved Cases**
- **K1 (G)**: Behavior in **SPLIT** cases is untested.  
- **K2 (B)**: Behavior in **SPLIT** cases is untested.  
- **K3 (R)**: Behavior in **BOTH_LEFT** cases is untested.  

#### **Observations**
- The trajectory achieves the goal state via a sequence of key presses that align with the above rules.  
- The final state after step 6 matches the goal, confirming the rules' validity for observed cases.  
- Untested cases (e.g., SPLIT for K1/K2, BOTH_LEFT for K3) require further validation.  

#### **Citations**
- **Trajectory H10**: Steps 1–6 demonstrate the rules for K1 (BOTH_LEFT), K2 (BOTH_LEFT/BOTH_RIGHT), and K3 (SPLIT/BOTH_RIGHT).  
- **Goal Achievement**: The reward of 1 confirms the rules' correctness for the recorded conditions.  

This skill provides actionable rules for future tasks in the same instance, while acknowledging unresolved scenarios.
