---
name: state-prediction-q09-h16
description: |
  Predicts queue state changes based on key presses and card position states using shared movement logic
---

### Skill: State Prediction for Q09-H16

**Purpose**  
Predicts queue state changes based on key presses and card position states using shared movement logic.

**When to Use**  
- When analyzing key press effects in trajectory H16.  

**Inputs / Expected Context**  
- Key (K1, K2, K3)  
- Color (R, B, G)  
- Current queue state  

**Workflow**  
1. [reuse skill: card-position-state-and-movement | when: determine position state | provides: position classification and movement]  
2. Confirm the queue state after movement matches the expected rearrangement based on the key and state.  

**Verification**  
- Confirm the queue state after movement matches the expected rearrangement based on the key and state.  

**Constraints / Guardrails**  
- Assumes the same key and case use consistent rules.  
- No effect if cards are already in target positions (e.g., K3 in step 4).  

**Output**  
- Updated queue state after applying the movement rule for the key and state.
