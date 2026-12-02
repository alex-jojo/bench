---
name: state-prediction-q01-h09
description: |
  Skill: Card Rearrangement via Color-Specific Rules
---

### Skill: Card Rearrangement via Color-Specific Rules  
**Applicability**: This skill applies to the instance where the goal queue is a permutation of the initial queue, with each color (R, B, G) appearing twice. Key presses (K1, K2, K3) correspond to colors R, B, G respectively.  

**Rules**:  
1. **BOTH_LEFT/LEFT_HALF**: If both cards of the pressed color are in positions 1–3 (left half), swap their positions.  
2. **BOTH_RIGHT/RIGHT_HALF**: If both cards are in positions 4–6 (right half), swap their positions.  
3. **SPLIT**: If one card is in the left half and the other in the right half, move the left card to the right half (position 6) and leave the right card in place.  

**Evidence**:  
- **K1 (R)**:  
  - Step 2: R14 (pos 4) and R38 (pos 5) are in the right half (BOTH_RIGHT). Swapping them results in R38 at pos 4 and R14 at pos 6.  
  - Step 3: R38 (pos 4) and R14 (pos 6) are in the right half (BOTH_RIGHT). Swapping them restores R14 to pos 4 and R38 to pos 6.  
- **K3 (G)**:  
  - Step 1: G14 (pos 1) and G13 (pos 5) are split (SPLIT). Moving G14 to pos 6 (right half) and leaving G13 in pos 5 results in G14 at pos 6.  
- **K2 (B)**:  
  - Step 4: B22 (pos 2) and B68 (pos 3) are in the left half (BOTH_LEFT). Swapping them would place B68 at pos 2 and B22 at pos 3, but the observed effect moves B68 to pos 6 (right half), suggesting a different rule. However, this step is an untested possibility due to conflicting observations.  

**Unresolved Cases**:  
- **K2 (B)** in **BOTH_LEFT** (Step 4): The observed effect does not match swapping (B68 moves to pos 6). This could indicate an alternative rule (e.g., moving both B cards to the right half) or an error in the trajectory. Further evidence is needed to confirm.  

**Conclusion**: The skill supports swapping in BOTH_LEFT/BOTH_RIGHT cases and moving the left card to the right half in SPLIT cases. The K2 (B) behavior in BOTH_LEFT remains unresolved.
