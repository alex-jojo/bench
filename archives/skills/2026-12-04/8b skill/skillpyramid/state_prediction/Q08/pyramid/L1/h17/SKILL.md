---
name: state-prediction-q08-h17
description: |
  Skill: Apply position-case-specific card movements for K1/G, K2/R, K3/B using shared detection logic
---

### Skill: Apply Position-Case Card Movements for K1/G, K2/R, K3/B

#### Purpose
Execute color-specific card rearrangements based on position cases (BOTH_LEFT, BOTH_RIGHT, SPLIT) for K1/G, K2/R, K3/B using shared detection logic.

#### When to Use
- When initiating a key press for K1 (G), K2 (R), or K3 (B) to rearrange cards based on their position cases.

#### Inputs / Expected Context
- A queue of six distinct cards (IDs and colors).
- A target key (K1, K2, or K3) associated with a color (G, R, or B).

#### Workflow
1. **Detect Position Case**:  
   [reuse skill: detect-position-case-and-move | when: position case detection | provides: position case classification]  
   - Identify the two cards of the target color (G/R/B) in the queue.  
   - Classify their positions as BOTH_LEFT (1–3), BOTH_RIGHT (4–6), or SPLIT (one in each half).  

2. **Apply Key-Specific Movement**:  
   - **For K2 (R)**:  
     - **BOTH_LEFT**: Swap the first card in the second half (positions 4–6) to the front, then move the two R cards to positions 2 and 3.  
     - **BOTH_RIGHT**: Swap the first card in the first half (positions 1–3) to position 2, then move the two R cards to positions 1 and 6.  
   - **For K1 (G)**:  
     - **BOTH_LEFT**: Swap the first card in the second half (positions 4–6) to the front, then move the two G cards to positions 2 and 3.  
     - **BOTH_RIGHT**: Swap the first card in the first half (positions 1–3) to position 2, then move the two G cards to positions 1 and 6.  
   - **For K3 (B)**:  
     - **BOTH_LEFT**: Swap the first card in the second half (positions 4–6) to the front, then move the two B cards to positions 2 and 3.  
     - **BOTH_RIGHT**: Swap the first card in the first half (positions 1–3) to position 2, then move the two B cards to positions 1 and 6.  

#### Verification
- Confirm the queue state reflects the applied movement for the specific key and position case.  
- Validate that the position case classification matches the detected card positions.

#### Constraints / Guardrails
- Assumes exactly two cards of the target color exist in the queue.  
- Movement rules are tailored to each key-color pair and may vary between cases.  
- K3's behavior in unresolved cases (e.g., SPLIT) requires further validation.

#### Output
- Updated queue state after applying key-specific movement based on position case.
