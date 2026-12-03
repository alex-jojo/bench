---
name: state-prediction-q09-h06
description: |
  Skill: Card Rearrangement via Color-Specific Rules with Position State Delegation
---

### Skill: Card Rearrangement via Color-Specific Rules with Position State Delegation

**Purpose**  
Applies color-specific card rearrangement rules using position state analysis to achieve target configurations.

**When to Use**  
- When a key press requires rearranging cards based on their position relative to the queue halves, using predefined movement patterns for K1, K2, and K3.

**Inputs / Expected Context**  
- Key (K1, K2, K3)  
- Color (R, B, G)  
- Current positions of the two cards of the color in the queue  

**Workflow**  
1. [reuse skill: card-position-state-and-movement | when: position state analysis | provides: position state detection and movement rules]  
2. Verify the queue state after movement matches the expected rearrangement based on the key and state.  

**Verification**  
- Confirm the queue state after movement matches the expected rearrangement based on the key and state.  

**Constraints / Guardrails**  
- Assumes the same key and case use consistent rules.  
- No effect if cards are already in target positions (e.g., K3 in step 4).  

**Output**  
- Updated queue state after applying the movement rule for the key and state.
