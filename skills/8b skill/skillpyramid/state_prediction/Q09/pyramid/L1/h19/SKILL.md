---
name: state-prediction-q09-h19
description: |
  Skill: Rearrangement Rules Based on Color and Position Cases (using shared atomic skill)
---

### Skill: Rearrangement Rules Based on Color and Position Cases

**Purpose**  
Applies position-based rearrangement rules for K1/K2/K3 by leveraging the shared atomic skill for state detection and movement.

**When to Use**  
- When a key press requires rearranging cards based on their position relative to the queue halves, using standardized atomic rules.

**Inputs / Expected Context**  
- Key (K1, K2, K3)  
- Color (R, B, G)  
- Current positions of the two cards of the color in the queue  

**Workflow**  
1. **Detect and Apply Movement**:  
   - Use [reuse skill: card-position-state-and-movement | when: position state detection | provides: BOTH_LEFT/BOTH_RIGHT/SPLIT classification and movement]  
   - The shared skill handles state classification and applies movement rules based on key (K1/K2/K3) and position state.  

**Verification**  
- Confirm the queue state after movement matches the expected rearrangement based on the key and state, as defined in the shared skill.  

**Constraints / Guardrails**  
- Assumes consistent rules for the same key and case combination.  
- No effect if cards are already in target positions (e.g., K3 in step 4).  

**Output**  
- Updated queue state after applying the movement rule for the key and state.
