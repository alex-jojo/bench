---
name: state-prediction-q06-h20
description: |
  **Skill Output:**
---

**Skill Output:**  
The rearrangement rules for keys K1, K2, and K3 are implemented via delegation to a general card rearrangement skill.  

**Supported Rules:**  
- **K2 (BOTH_RIGHT):** Swaps blue cards with first two positions.  
- **K3 (BOTH_LEFT):** Shifts red cards right by two positions.  
- **K1 (SPLIT):** No action (cards remain in original positions).  

**Unresolved Cases:**  
- The rule for K2 when both blue cards are in the **left half** (e.g., positions 2–3) is unclear. In the fourth step, blues in positions 2–3 shifted to 3–4, but this does not align with a clear pattern.  
- The rule for K3 when blue cards are in the **right half** is not tested in the provided trajectories.  

**Evidence:**  
- Trajectory H20 shows K2 swaps blue cards when in the right half (step 1) and shifts them when in the left half (step 4).  
- K3 shifts red cards right when in the left half (step 2).  
- K1 leaves green cards unchanged when split (step 3).  

**Conclusion:**  
The rules are consistent for K2 and K3 in the tested cases, but K1’s behavior for split positions is untested. Further trajectories are needed to confirm K2’s left-half rule.

# Card Rearrangement Based on Branch  

## Purpose  
Apply standardized card rearrangement logic based on key color and position cases to achieve target states.  

## When to Use  
When a key press is made and the color-assigned branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) is determined.  

## Inputs / Expected Context  
- Current queue state (6-card sequence)  
- Key pressed (K1, K2, or K3)  
- Color assigned to the key (G, B, or R)  

## Workflow  
1. Identify both cards of the color in the current queue  
2. Determine their positions:  
   - BOTH_LEFT: Both in positions 1–3  
   - BOTH_RIGHT: Both in positions 4–6  
   - SPLIT: One in each half  
3. [reuse skill: card-rearrangement-based-on-branch | when: key color and branch determined | provides: rearrangement based on branch and color]  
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
