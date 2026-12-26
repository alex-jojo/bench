---
name: state-prediction-q12-h02
description: |
  Provisional Skill: Key Press Effects Based on Color Distribution
---

### Provisional Skill: Key Press Effects Based on Color Distribution

**Supported Rules:**
- **K1 (Blue):**  
  - **BOTH_LEFT (positions 1-3):** Moves both blue cards to the front (positions 1 and 2).  
  - **BOTH_RIGHT (positions 4-6):** Moves both blue cards to the left half (positions 1-3).  
  - **SPLIT (one in each half):** Moves both blue cards to the right half (positions 4-6).  

- **K2 (Green):**  
  - **BOTH_LEFT (positions 1-3):** Moves both green cards to the front (positions 1 and 2).  
  - **BOTH_RIGHT (positions 4-6):** Moves both green cards to the left half (positions 1-3).  
  - **SPLIT (one in each half):** Moves both green cards to the right half (positions 4-6).  

- **K3 (Red):**  
  - **BOTH_LEFT (positions 1-3):** Swaps the positions of the two red cards (e.g., moves the left red card to the front).  
  - **BOTH_RIGHT (positions 4-6):** Moves both red cards to the left half (positions 1-3).  
  - **SPLIT (one in each half):** Moves the left red card to the front, leaving the right red card in place.  

**Applicability:**  
These rules are derived from the trajectory **H02**, where key presses consistently altered the queue based on the color distribution. For example:  
- **K1** in **SPLIT** (step 4) moved blue cards from positions 3 and 4 to 4 and 5 (right half).  
- **K2** in **SPLIT** (step 1) moved green cards from positions 3 and 5 to 5 and 6 (right half).  
- **K3** in **BOTH_LEFT** (step 2) swapped red cards from positions 2 and 3 to 1 and 3.  

**Unresolved Cases:**  
- **K3** behavior in **SPLIT** (e.g., step 6) is ambiguous: the right red card (position 6) was moved to position 5, but the exact mechanism (swap, shift, or other) remains unclear.  
- **K3** in **BOTH_LEFT** may involve sequential swaps rather than a fixed pattern.  

**Evidence-Ruled Out:**  
- Pressing a key does not affect the queue if both cards of the color are already in the correct positions (e.g., no step in the trajectory achieved the goal state).  
- The same key and case always use the same rearrangement rule (confirmed by consistent behavior in H02).  

**Example:**  
In step 1 (K2, SPLIT), the green cards (positions 3 and 5) were moved to positions 5 and 6, aligning with the **SPLIT → right half** rule.  

**Note:** This skill applies to the instance **Q12** and assumes the same color distribution rules for future tasks.
