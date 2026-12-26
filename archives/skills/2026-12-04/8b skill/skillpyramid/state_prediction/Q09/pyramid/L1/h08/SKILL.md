---
name: state-prediction-q09-h08
description: |
  Skill: Color-Position Rearrangement Rules for K1, K2, and K3 with delegated position state detection
---

### Skill: Color-Position Rearrangement Rules for K1, K2, and K3  

**Purpose**  
Apply key-specific movement rules for K1, K2, and K3 by reusing the shared atomic skill for position state detection and movement logic.

**When to Use**  
- When a key press requires rearranging cards based on their position relative to the queue halves, using predefined rules for K1, K2, and K3.

**Inputs / Expected Context**  
- Key (K1, K2, K3)  
- Color (R, B, G)  
- Current queue state  

**Workflow**  
1. [reuse skill: card-position-state-and-movement | when: determining position state | provides: position state detection and movement rules]  

**Verification**  
- Confirm the queue state after movement matches the expected rearrangement based on the key and state.  

**Constraints / Guardrails**  
- Assumes the same key and case use consistent rules.  
- No effect if cards are already in target positions (e.g., K3 in step 4).  

**Output**  
- Updated queue state after applying the movement rule for the key and state.
