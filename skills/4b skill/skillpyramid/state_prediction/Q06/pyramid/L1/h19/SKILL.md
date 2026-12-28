---
name: state-prediction-q06-h19
description: |
  Skill: Key Press Rules for Q06 Instance with General Rearrangement Logic
---

# Key Press Rules for Q06 Instance

## Purpose  
Apply standardized key press logic using a general card rearrangement rule for Q06 instance.

## When to Use  
When a key press is made and the color-assigned branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) is determined.

## Inputs / Expected Context  
- Current queue state (6-card sequence)  
- Key pressed (K1, K2, or K3)  
- Color assigned to the key (G, B, or R)  

## Workflow  
[reuse skill: card-rearrangement-based-on-branch | when: key press and color branch determined | provides: rearrangement logic]  
1. Identify both cards of the color in the current queue  
2. Determine their positions:  
   - BOTH_LEFT: Both in positions 1–3  
   - BOTH_RIGHT: Both in positions 4–6  
   - SPLIT: One in each half  
3. Apply corresponding action:  
   - BOTH_LEFT/BOTH_RIGHT: Swap cards between halves  
   - SPLIT: Move right card to left/right half based on key color  
4. Generate new queue state by rearranging cards according to the action  

## Verification  
- Confirm that the action aligns with the branch type and color-specific rules  
- Ensure the queue state reflects the expected rearrangement  

## Constraints / Guardrails  
- Apply same rearrangement rule for identical key-color-branch combinations  
- Maintain 6 distinct cards in the queue  
- Use exact position mapping for card swaps/moves  

## Output  
Rearranged 6-card queue state after applying the determined action for the key press.

**Applicability:**  
- These rules apply to the observed cases where the two cards of the inspected color are split. For example:  
  - **K2** in trajectory H19: Split B cards (positions 3 and 5) → moved to positions 2 and 4 (left).  
  - **K3** in trajectory H19: Split R cards (positions 4 and 6) → moved to positions 5 and 6 (right).  
  - **K1** in trajectory H19: Split G cards (positions 4 and 6) → no change.  

**Unresolved Cases:**  
- **BOTH_LEFT/RIGHT:** Rules for when the two cards are in the same half (e.g., both in first/second half) are not tested in the provided trajectories. For example:  
  - If K2 (B) has both cards in the first half, the rule is not determined by the data.  
  - If K3 (R) has both cards in the second half, the rule is not confirmed.  

**Evidence:**  
- Trajectory H19 confirms the split-based rules for K1, K2, and K3. No terminal reward is achieved (reward=0), indicating the goal (goal: ["G5","B51","B53","R17","G4","R26"]) is not reached within the budget (budget=6). Failed transitions (e.g., K3 steps 4-6) show correct individual steps but no overall success.  

**Unverified Possibilities:**  
- The rules for **BOTH_LEFT** or **BOTH_RIGHT** scenarios for any key are untested and cannot be inferred from the given data. Alternative explanations (e.g., swapping, rotating) remain possible but unsupported.
