---
name: state-prediction-q06-h17
description: |
  Skill: Rearrangement Rules for Keys in Instance Q06
---

### Skill: Rearrangement Rules for Keys in Instance Q06

**Supported Rules and Applicability:**

1. **Key K3 (Color R):**
   - **Split (cards in different halves):** Move each red card **one position to the right**.  
     - *Example:* In step 1, red cards at positions 3 (R22) and 5 (R67) → after pressing, R22 moves to 4, R67 to 6.  
     - *Example:* In step 4, red cards at positions 2 (R22) and 4 (R67) → after pressing, R22 moves to 3, R67 to 5.  
   - **Unresolved:** Behavior when both red cards are in the same half (BOTH_LEFT or BOTH_RIGHT) is not observed in the trajectory.

2. **Key K1 (Color G):**
   - **BOTH_LEFT:** Move the **second green card to the end** of the queue.  
     - *Example:* In step 2, green cards at positions 1 (G93) and 3 (G96) → after pressing, G96 moves to position 6.  
     - *Example:* In step 3, green cards at positions 1 (G93) and 2 (G96) → after pressing, G96 moves to position 6.  
   - **Split:** Move the **second green card to the end** (same as BOTH_LEFT).  
     - *Example:* In step 3, green cards at positions 1 and 2 → after pressing, G96 moves to position 6.  
   - **Unresolved:** Behavior when both green cards are in the second half (BOTH_RIGHT) is not observed.

3. **Key K2 (Color B):**
   - **BOTH_RIGHT:** Swap the **left blue card to the first half** and the **right blue card to the second half**.  
     - *Example:* In step 5, blue cards at positions 4 (B80) and 6 (B69) → after pressing, B80 moves to position 2, B69 to position 4.  
   - **Split:** Move the **left blue card to the first half** and the **right blue card to the second half**.  
     - *Example:* In step 6, blue cards at positions 2 (B69) and 4 (B80) → after pressing, B69 moves to position 1, B80 to position 3.  
   - **Unresolved:** Behavior when both blue cards are in the first half (BOTH_LEFT) is not observed.

**Unresolved Cases:**  
- For **K3**, rules for BOTH_LEFT or BOTH_RIGHT are not tested.  
- For **K1**, rules for BOTH_RIGHT are not tested.  
- For **K2**, rules for BOTH_LEFT are not tested.  

**Evidence:**  
- Trajectory H17 demonstrates the rules for split and BOTH_LEFT/BOTH_RIGHT scenarios.  
- The terminal reward confirms the goal was achieved using these rules.  
- Unresolved cases may require further testing with different initial queues.  

**Note:** This skill applies to the specific instance Q06 and is based on the provided trajectory. Alternative explanations exist for untested cases.
