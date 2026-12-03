---
name: state-prediction-q11-h07
description: |
  Skill: Color-Based Rearrangement Rules for Key Presses using color-position-swap
---

### Skill: Color-Based Rearrangement Rules for Key Presses

**Supported Rules:**  
- [reuse skill: color-position-swap | when: color-based swap | provides: half-position rearrangement] for core card movement logic.  
- Maintains key-specific behavior for K1/R, K2/G, K3/B as defined in inspection_colors.  

**Applicability:**  
- Applies when the key's assigned color (K1: Red, K2: Green, K3: Blue) has two cards in the queue (BOTH_LEFT, BOTH_RIGHT, or SPLIT states).  
- The same rearrangement rule is consistently applied for a given key and case.  

**Workflow**  
1. **Determine Position State:** Check if the two cards of the key's assigned color are in BOTH_LEFT (positions 1–3), BOTH_RIGHT (positions 4–6), or SPLIT (one in each half).  
2. **Trigger Swap Logic:** Use [reuse skill: color-position-swap | when: color-based swap | provides: half-position rearrangement] to execute the appropriate rearrangement based on the position state.  
3. **Validate Outcome:** Confirm the queue reflects the expected rearrangement (e.g., BOTH_LEFT → BOTH_RIGHT, SPLIT → left-half adjustment).  

**Verification**  
- Confirm the cards' positions in the queue after the operation.  
- Validate that the movement follows the specified rules for the color and state.  

**Constraints / Guardrails**  
- Depends on color-position-swap for positional swaps.  
- Assumes two distinct cards of the assigned color are present.  
- Does not handle overlapping moves or simultaneous key presses.  
- Requires the queue to maintain six distinct cards throughout the process.  

**Output**  
- The queue with cards rearranged according to the specified rules for the color and position state.
