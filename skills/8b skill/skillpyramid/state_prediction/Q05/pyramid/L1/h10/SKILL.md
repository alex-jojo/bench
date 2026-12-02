---
name: state-prediction-q05-h10
description: |
  Skill: Key Press Effects Based on Color and Position with Reuse
---

### Skill: Key Press Effects Based on Color and Position

**Supported Rules:**
1. **K3 (G):**  
   - **BOTH_LEFT:** Swaps the two G cards to the left, arranging them adjacently in the first two positions.  
     *Example:* Initial positions [1,3] → [1,2].  
   - **BOTH_RIGHT:** Moves one G card to the left and the other to the right, creating a split.  
     *Example:* Positions [5,6] → [1,6].  
   - **SPLIT:** Swaps the split G cards to the left and right.  

2. **K1 (B):**  
   - **BOTH_RIGHT:** Moves one B card to the left and the other to the right.  
     *Example:* Positions [5,6] → [1,5].  
   - **BOTH_LEFT:** No observed effect in this trajectory (untested).  

3. **K2 (R):**  
   - **BOTH_LEFT:** Sometimes swaps R cards to split positions (e.g., [4,5] → [2,5]).  
     *Example:* Positions [4,5] → [2,5].  
   - **BOTH_RIGHT:** Unobserved in this trajectory (untested).  

**Unresolved Cases:**  
- **K2 (R) on BOTH_LEFT:** The effect varies (no change in some cases, split in others).  
- **K1 (B) on BOTH_LEFT:** No evidence to confirm or deny its effect.  
- **K3 (G) on SPLIT:** The trajectory only shows one split case, insufficient to generalize.  

**Evidence Basis:**  
- Trajectory H10 (steps 1–7) provides transitions for K1, K2, and K3 under both LEFT, RIGHT, and SPLIT scenarios.  
- Terminal reward 0 indicates the goal was not achieved within the budget, but intermediate steps validate some rules.  

**Applicability:**  
Use these rules for rearranging cards when both cards of the target color are in the same half (BOTH_LEFT/BOTH_RIGHT) or split. Unresolved cases require further testing.

## Workflow
[reuse skill: color-position-rearrangement | when: color and positional state are identified | provides: standardized rearrangement]  
1. **Identify the color** associated with the key press (K1/B, K2/R, K3/G).  
2. **Determine the positional state** of the two cards (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
3. **Apply the rearrangement rule** via the shared skill.  
4. **Cost one action** regardless of queue change.  

## Verification
- Confirm the positional state before and after the action.  
- Ensure the action cost is applied.  

## Constraints / Guardrails
- The same key and positional state always use the same rearrangement rule.  
- Action costs one action even if the queue remains unchanged.  
- This skill assumes consistent behavior across all instances for the same color and positional state.
