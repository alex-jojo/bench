---
name: state-prediction-q09-h17
description: |
  Delegates position state detection and movement logic to the shared atomic skill for consistent key-color rearrangement
---

### Skill: Key Press Effects Based on Color and Positional Split

**Purpose**  
Serves as a wrapper skill that delegates position state detection and movement logic to the shared atomic skill, ensuring consistent behavior across all key-color combinations.

**When to Use**  
- When a key press requires rearranging cards based on their position relative to the queue halves, using standardized position-state detection and movement logic from the shared skill.

**Inputs / Expected Context**  
- Key (K1, K2, K3)  
- Color (R, B, G)  
- Current positions of the two cards of the color in the queue  

**Workflow**  
1. **Delegate to Shared Skill**:  
   - Use [reuse skill: card-position-state-and-movement | when: position state detection | provides: position state classification (BOTH_LEFT/BOTH_RIGHT/SPLIT) and movement execution] to handle both state detection and movement rules based on the key and color.  

**Verification**  
- Confirm the queue state after movement matches the expected rearrangement based on the key and state.  

**Constraints / Guardrails**  
- Assumes the same key and case use consistent rules.  
- No effect if cards are already in target positions (e.g., K3 in step 4).  

**Output**  
- Updated queue state after applying the movement rule for the key and state.
