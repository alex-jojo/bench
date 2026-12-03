---
name: state-prediction-q09-h05
description: |
  Skill: Delegates color-based rearrangement to card-position-state-and-movement for position state detection and movement
---

### Skill: Color-Based Rearrangement Delegate

**Purpose**  
Delegates color-specific rearrangement logic to the shared atomic skill for position state detection and movement.

**When to Use**  
- When a key press requires rearranging cards based on their position relative to the queue halves and color-specific rules.

**Inputs / Expected Context**  
- Key (K1, K2, K3)  
- Color (R, B, G)  
- Current queue state  

**Workflow**  
1. **Delegate to Shared Skill**:  
   - Use [reuse skill: card-position-state-and-movement | when: position state determination | provides: position-based movement logic] to handle color-specific rearrangement based on the key, color, and queue state.  

**Verification**  
- Confirm the queue state after movement matches the expected rearrangement based on the key and state.  

**Constraints / Guardrails**  
- Assumes the same key and case use consistent rules.  
- No effect if cards are already in target positions (e.g., K3 in step 4).  

**Output**  
- Updated queue state after applying the movement rule for the key and state.
