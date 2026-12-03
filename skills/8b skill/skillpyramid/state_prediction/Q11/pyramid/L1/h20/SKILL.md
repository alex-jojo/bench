---
name: state-prediction-q11-h20
description: |
  Skill: Color-Driven Half Reversal with atomic swap using shared operation
---

### Skill: Color-Driven Half Reversal with atomic swap

**Supported Rules:**  
When both cards of the key's color are in the **same half** (left or right), pressing the key **triggers a positional swap** to the opposite half. Split cases are untested.  

**Applicability:**  
This rule applies to the observed trajectory (H20) where:  
- **K2 (G)**: Both G cards were in the right half (positions 4–6), so pressing K2 triggered a swap to the left half (positions 3–4).  
- **K3 (B)**: Both B cards were in the left half (positions 1–3), so pressing K3 triggered a swap to the right half (positions 4–5).  
- **K1 (R)**: Both R cards were in the right half (positions 5–6), so pressing K1 triggered a partial swap (one R card to position 2).  
- **K3 (B)**: Both B cards were in the right half (positions 4–5), so pressing K3 triggered a swap to the left half (positions 3–4), completing the goal.  

**Unresolved Cases:**  
- **Split cases** (one card in each half) are not tested in this trajectory.  
- The exact rearrangement logic (e.g., swapping, shifting, or partial moves) remains unspecified.  

**Evidence:**  
The terminal reward (reward=1) confirms that following this rule achieves the goal within the budget. Failed episodes in other contexts might reveal alternative behaviors, but this rule is consistent with the recorded steps.  

**Citation:**  
Trajectory H20 demonstrates the rule's validity for same-half cases. Split cases require further exploration.

[reuse skill: color-position-swap | when: both cards in same half | provides: positional swap between halves]

**Workflow**  
1. Identify the key's assigned color (K1/R, K2/G, K3/B).  
2. Determine the position state of both cards: BOTH_LEFT, BOTH_RIGHT, or SPLIT.  
3. If BOTH_LEFT or BOTH_RIGHT:  
   - Trigger [reuse skill: color-position-swap] to move cards to the opposite half.  
4. If SPLIT:  
   - Apply untested logic (not implemented in this skill).  
5. Verify the queue state matches expected post-swap positions.  

**Constraints / Guardrails**  
- Applies only to the color assigned to the key (K1/R, K2/G, K3/B).  
- Assumes two distinct cards of the assigned color are present in the queue.  
- Does not handle overlapping moves or simultaneous key presses.
