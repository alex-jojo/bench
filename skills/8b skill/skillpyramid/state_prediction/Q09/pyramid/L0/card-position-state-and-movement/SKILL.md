---
name: card-position-state-and-movement
description: |
  Determines card position state (BOTH_LEFT/BOTH_RIGHT/SPLIT) and applies movement rules based on key (K1/K2/K3) and color (R/B/G)
---

### Skill: Card Position State and Movement

**Purpose**  
Detects the position state of a color's cards and applies movement rules based on the key (K1/K2/K3) and state.

**When to Use**  
- When a key press requires rearranging cards based on their position relative to the queue halves.

**Inputs / Expected Context**  
- Key (K1, K2, K3)  
- Color (R, B, G)  
- Current positions of the two cards of the color in the queue  

**Workflow**  
1. **Determine Position State**:  
   - **BOTH_LEFT**: Both cards in positions 1–3.  
   - **BOTH_RIGHT**: Both cards in positions 4–6.  
   - **SPLIT**: One card in left half (1–3), one in right half (4–6).  

2. **Apply Movement Rule**:  
   - **K1 (Red)**:  
     - **BOTH_LEFT**: Move right card to end of right half (position 6).  
     - **BOTH_RIGHT**: Move both cards to left half (positions 1–3).  
     - **SPLIT**: Move left card to right half.  
   - **K2 (Blue)**:  
     - **BOTH_LEFT**: Move right card to end of queue (position 6).  
     - **BOTH_RIGHT**: No change.  
     - **SPLIT**: Move left card to right half.  
   - **K3 (Green)**:  
     - **BOTH_LEFT**: Move both cards to right half (positions 4–6).  
     - **BOTH_RIGHT**: Move left card to left half.  
     - **SPLIT**: Move left card to left half.  

**Verification**  
- Confirm the queue state after movement matches the expected rearrangement based on the key and state.  

**Constraints / Guardrails**  
- Assumes the same key and case use consistent rules.  
- No effect if cards are already in target positions (e.g., K3 in step 4).  

**Output**  
- Updated queue state after applying the movement rule for the key and state.

[reuse skill: card-position-state-and-movement | when: position state detection | provides: card position analysis]
