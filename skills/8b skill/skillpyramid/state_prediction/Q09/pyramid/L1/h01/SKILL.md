---
name: state-prediction-q09-h01
description: |
  Skill for applying key press effects based on card position states via reuse of card-position-state-and-movement
---

### Skill: Key Press Effects Based on Card Position States

**Purpose**  
Applies key-specific movement rules based on card position states (BOTH_LEFT/BOTH_RIGHT/SPLIT) by reusing the shared `card-position-state-and-movement` skill.

**When to Use**  
- When a key press requires rearranging cards based on their position relative to the queue halves.

**Inputs / Expected Context**  
- Key (K1, K2, K3)  
- Color (R, B, G)  
- Current positions of the two cards of the color in the queue  

**Workflow**  
1. **Detect Position State**:  
   Use `[reuse skill: card-position-state-and-movement | when: key press requires rearrangement | provides: position state detection and movement rules]` to determine if cards are in BOTH_LEFT, BOTH_RIGHT, or SPLIT state.  
2. **Execute Movement**:  
   Delegate to `card-position-state-and-movement` to apply key-specific rearrangement rules based on detected state and color.  

**Verification**  
- Confirm queue state matches expected rearrangement via `card-position-state-and-movement`'s validation.  

**Constraints / Guardrails**  
- Assumes consistent rules for same key and case.  
- No effect if cards are already in target positions (e.g., K3 in step 4).  

**Output**  
- Updated queue state after applying the movement rule for the key and state.
