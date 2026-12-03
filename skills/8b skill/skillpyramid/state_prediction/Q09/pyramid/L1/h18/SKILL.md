---
name: state-prediction-q09-h18
description: |
  Skill: Rearrangement Rule for Key Presses Based on Card Position
---

### Skill: Rearrangement Rule for Key Presses Based on Card Position

**Purpose**  
Applies position-based rearrangement rules for key presses by reusing the atomic card position state detection and movement logic.

**When to Use**  
- When a key press requires rearranging cards based on their position relative to the queue halves, using the shared position-state detection logic.

**Inputs / Expected Context**  
- Key (K1, K2, K3)  
- Color (R, B, G)  
- Current positions of the two cards of the color in the queue  

**Workflow**  
1. [reuse skill: card-position-state-and-movement | when: position state detection needed | provides: position state analysis and movement application]  
2. Confirm the queue state after movement matches the expected rearrangement based on the key and state.  

**Verification**  
- Confirm the queue state after movement matches the expected rearrangement based on the key and state.  

**Constraints / Guardrails**  
- Assumes the same key and case use consistent rules.  
- No effect if cards are already in target positions (e.g., K3 in step 4).  

**Output**  
- Updated queue state after applying the movement rule for the key and state.
