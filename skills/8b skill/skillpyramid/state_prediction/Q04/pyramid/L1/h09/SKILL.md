---
name: state-prediction-q04-h09
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 with Reuse
---

### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

1. **K1 (Red, R):**  
   - **Split (one card in positions 1–3, one in 4–6):**  
     ```text
     [reuse skill: move-right-card-to-left-half-in-split-cases | when: K1 split | provides: move right card to position 4]
     ```  
     *Example:* In trajectory H09, pressing K1 on initial queue `["G99","B59","R35","B49","R54","G25"]` (R at positions 3 and 5) resulted in `["G99","B59","B49","R54","G25","R35"]` (R at 6 and 4).  

2. **K2 (Green, G):**  
   - **Split (one card in positions 1–3, one in 4–6):**  
     ```text
     [reuse skill: move-right-card-to-left-half-in-split-cases | when: K2 split | provides: move right card to position 3]
     ```  
     *Example:* In trajectory H09, pressing K2 on queue `["B49","G99","B59","R54","G25","R35"]` (G at 2 and 5) resulted in `["B49","G99","R54","G25","R35","B59"]` (G at 2 and 4).  

3. **K3 (Blue, B):**  
   - **Both_Left (both cards in positions 1–3):**  
     - Move the left card to the front (position 1).  
     - Leave the right card in its original position.  
     *Example:* In trajectory H09, pressing K3 on queue `["G99","B59","B49","R54","G25","R35"]` (B at 2 and 3) resulted in `["B49","G99","B59","R54","G25","R35"]` (B at 1 and 3).  

**Unresolved Cases:**  
- **K1 (R):** Behavior when both cards are in the same half (both_left or both_right) is untested.  
- **K2 (G):** Behavior when both cards are in the same half (both_left or both_right) is untested.  
- **K3 (B):** Behavior when both cards are in the second half (both_right) is untested.  

**Observations:**  
- The rules are consistent with the observed transitions in trajectory H09.  
- The terminal reward (0) indicates the goal state was not achieved within the budget, but individual steps may have been correct.  
- The same key and case always use the same rearrangement rule, as per the problem constraints.  

**Caveats:**  
- A single example cannot establish an always/never rule.  
- Alternative explanations for untested cases are possible but not ruled out by the provided evidence.
