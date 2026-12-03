---
name: state-prediction-q09-h13
description: |
  Skill: Rearrangement Rules for Key Presses using position-based movement
---

### Skill: Rearrangement Rules for Key Presses

#### Purpose  
Applies position-based rearrangement rules for K1, K2, and K3 using the card-position-state-and-movement skill for atomic operations.

#### When to Use  
- When a key press (K1/K2/K3) requires rearranging cards based on their position state (BOTH_LEFT/BOTH_RIGHT/SPLIT) and color.

#### Inputs / Expected Context  
- Key (K1, K2, K3)  
- Color (R, B, G)  
- Current positions of the two cards of the color in the queue  

#### Workflow  
1. **Execute Position-Based Movement**:  
   - Use [reuse skill: card-position-state-and-movement | when: position state detection | provides: BOTH_LEFT/BOTH_RIGHT/SPLIT classification] to detect the position state and apply key-specific movement rules.  
2. **Verify**: Confirm the queue state matches expected rearrangement from trajectory H13.  

#### Verification  
- Check if the queue state after movement aligns with documented examples (e.g., K1's BOTH_RIGHT swaps, K2's SPLIT swaps).  

#### Constraints / Guardrails  
- Assumes consistent rules for the same key and case.  
- No effect if cards are already in target positions (e.g., K3 in step 4).  

#### Output  
- Updated queue state after applying the movement rule for the key and state.
