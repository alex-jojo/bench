---
name: state-prediction-q03-h17
description: |
  Skill: Rearrangement Rules for Keys Based on Trajectory H17
---

### Skill: Rearrangement Rules for Keys Based on Trajectory H17

**Supported Rules:**

1. **Key K2 (Red):**
   - **Case: BOTH_RIGHT**  
     When both red cards are in positions 4–6, pressing K2 moves the right red card (position 6) to position 2, while the left red card (position 4) remains in position 4.  
     *Example:* Trajectory H17, Step 1: Before `["G80","G56","B34","R24","B70","R7"]` (positions 4 and 6), after `["G80","R7","B34","R24","B70","G56"]` (positions 2 and 4).  
     *Unresolved:* No further steps for K2; rule may not generalize beyond this case.

2. **Key K3 (Blue):**
   - **Case: BOTH_LEFT**  
     When both blue cards are in positions 1–3, pressing K3 moves them to positions 1 and 5.  
     *Example:* Trajectory H17, Step 4: Before `["B34","R24","B70","G56","G80","R7"]` (positions 1 and 3), after `["B34","R24","G80","G56","B70","R7"]` (positions 1 and 5).  
   - **Case: SPLIT**  
     When blue cards are split (one in 1–3, one in 4–6), pressing K3 moves them to positions 2 and 4 (from 3 and 5) or positions 1 and 3 (from 2 and 4).  
     *Example:* Trajectory H17, Step 2: Before `["G80","R7","B34","R24","B70","G56"]` (positions 3 and 5), after `["R7","B34","R24","B70","G56","G80"]` (positions 2 and 4).  
     *Example:* Trajectory H17, Step 3: Before `["R7","B34","R24","B70","G56","G80"]` (positions 2 and 4), after `["B34","R24","B70","G56","G80","R7"]` (positions 1 and 3).  
   - **Case: BOTH_RIGHT**  
     When both blue cards are in positions 4–6, pressing K3 moves them to positions 4 and 6 (no change).  
     *Example:* Trajectory H17, Step 5: Before `["B34","R24","G80","G56","B70","R7"]` (positions 1 and 5, SPLIT), after `["R24","G80","G56","B70","R7","B34"]` (positions 4 and 6, BOTH_RIGHT).  

**Unresolved Cases:**  
- The rule for K2 when both red cards are in the left half (BOTH_LEFT) is untested.  
- For K3, the behavior when both blue cards are in the right half (BOTH_RIGHT) may require further observation.  

**Observations:**  
- The terminal reward (reward: 1) in H17 confirms the goal state `["R24","G80","G56","B70","R7","B34"]` was achieved.  
- The sequence of steps demonstrates that K3's rules are consistent with cycling blue cards through positions based on their initial case.  
- K2's rule for BOTH_RIGHT is confirmed but may not apply to other cases.  

**Citations:**  
- Trajectory H17, Steps 1–5.  
- Public task context: Queue changes before and after key presses.
