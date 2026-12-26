---
name: state-prediction-q01-h01
description: |
  Skill: Color-Based Rearrangement Rules for Key Presses
---

### Skill: Color-Based Rearrangement Rules for Key Presses

**Supported Rules:**
1. **K1 (Red):**  
   - **Split (one card in left half, one in right):** Swaps both cards to the left half (positions 1–3).  
   - **Both in left half:** Swaps their positions (e.g., step 2: R4 and R8 swapped to positions 1 and 2).  
   - **Untested:** Behavior when both cards are in the right half.  

2. **K2 (Blue):**  
   - **Split (one in left, one in right):** Swaps the two B cards (e.g., step 1: B7 and B2 swapped to positions 3 and 6).  
   - **Both in right half:** Moves the left B card to the front (position 1), keeping the right B in place (e.g., step 3: B2 moved to position 1).  
   - **Untested:** Behavior when both cards are in the left half.  

3. **K3 (Green):**  
   - **Split (one in left, one in right):** Moves both G cards to the right half (positions 4–6).  
   - **Untested:** Behavior when both cards are in the left half.  

**Observations:**  
- The trajectory achieved the goal state (reward 1) using these rules.  
- Pressing keys when cards are in **split** positions consistently triggered swaps or relocations to specific halves.  
- **Unresolved cases:** Rules for when both cards are in the same half (left or right) for K1, K2, or K3 remain untested.  

**Evidence:**  
- Trajectory H01 (steps 1–4) demonstrates the observed rules.  
- Pressing K3 in step 4 (split G cards) moved them to the right half, aligning with the goal state.  

**Note:** This skill applies only to the instance described and assumes consistent behavior for the same key and case. Other scenarios may require further testing.
