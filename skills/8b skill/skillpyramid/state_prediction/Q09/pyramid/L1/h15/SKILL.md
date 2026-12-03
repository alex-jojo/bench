---
name: state-prediction-q09-h15
description: |
  Delegates card position state detection and movement logic to the shared `card-position-state-and-movement` skill based on key and color
---

### Provisional Skill for Instance Q09

**Purpose**  
Delegates card position state detection and movement logic to the shared `card-position-state-and-movement` skill based on key and color.

**When to Use**  
- When a key press requires rearranging cards based on their position relative to the queue halves, using the shared position-state detection logic.

**Inputs / Expected Context**  
- Key (K1, K2, K3)  
- Color (R, B, G)  
- Current positions of the two cards of the color in the queue  

**Workflow**  
1. **Determine Position State**:  
   - Use [reuse skill: card-position-state-and-movement | when: BOTH_LEFT | provides: position-based rearrangement] for both-left states.  
   - Use [reuse skill: card-position-state-and-movement | when: BOTH_RIGHT | provides: position-based rearrangement] for both-right states.  
   - Use [reuse skill: card-position-state-and-movement | when: SPLIT | provides: position-based rearrangement] for split states.  

2. **Apply Movement Rule**:  
   - Triggers the shared skill's movement logic based on the key and detected state.  

**Verification**  
- Confirm the queue state after movement matches the expected rearrangement based on the key and state.  

**Constraints / Guardrails**  
- Assumes the same key and case use consistent rules from the shared skill.  
- No effect if cards are already in target positions (e.g., K3 in step 4).  

**Applicability**  
These rules apply to the observed cases in the trajectory. Untested scenarios (e.g., K2 with both B cards in positions 1–2) are now handled by the abstracted skill.  

**Citations**  
- Trajectory H15: Steps 1–6 provide evidence for the rules above.  
- Terminal reward 0 indicates the goal was not achieved within the budget, but intermediate steps show valid key press effects.
