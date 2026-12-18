---
name: state-prediction-q03-h04
description: |
  Skill: Rearrangement Rules for K1, K2, K3 Based on Split Cases
---

### Skill: Rearrangement Rules for K1, K2, K3 Based on Split Cases

**Rules for Split Cases (both cards of the color in different halves):**

- **K1 (Green):**  
  - **Action:** Move the left green card to the **left half's end** (position 3), and leave the right green card unchanged.  
  - **Example:** From positions 1 and 6 → positions 3 and 6.  

- **K2 (Red):**  
  - **Action:** Move the left red card to the **left half's start** (position 1), and leave the right red card unchanged.  
  - **Example:** From positions 3 and 6 → positions 1 and 6.  

- **K3 (Blue):**  
  - **Action:** Move the left blue card to the **left half's start** (position 1), and move the right blue card to the **right half's start** (position 4).  
  - **Example:** From positions 3 and 6 → positions 2 and 5 (first step), or from positions 2 and 5 → positions 1 and 4 (third step).  

**Applicability:**  
These rules apply **only to split cases** (one card in each half). The trajectory does not provide evidence for rules when both cards are in the same half (BOTH_LEFT or BOTH_RIGHT).  

**Unresolved Cases:**  
- Rules for **BOTH_LEFT** or **BOTH_RIGHT** scenarios are not tested in this instance.  
- The terminal reward (reward: 1) confirms the sequence of actions achieved the goal, but does not validate the rules for unobserved cases.  

**Evidence:**  
- Trajectory H04 (steps 1–4) demonstrates consistent behavior for split cases across all three keys.  
- No contradictions in the observed transitions.  

**Note:** This skill is specific to the split cases observed in the given trajectory and does not generalize to untested scenarios.
