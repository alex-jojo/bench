---
name: state-prediction-q02-h06
description: |
  Skill: Card Position Reversal via Key Presses
---

### Skill: Card Position Reversal via Key Presses  
**Supported Rules:**  
- **BOTH_LEFT → Move both cards to the right half (positions 4–6).**  
- **BOTH_RIGHT → Move both cards to the left half (positions 1–3).**  
- **SPLIT → Move both cards to the right half.**  

**Applicability:**  
- Use this rule when pressing a key (K1, K2, or K3) to rearrange the queue. The key’s color determines the target color to move.  
- **K1 (Blue):** Targets both B cards.  
- **K2 (Green):** Targets both G cards.  
- **K3 (Red):** Targets both R cards.  

**Unresolved Cases:**  
- **SPLIT Case Ambiguity:** The trajectory shows that pressing a key when cards are split (one in left, one in right) moves both to the right. However, this may not always apply if the split involves different color distributions or other states.  

**Evidence from Trajectory H06:**  
- **Step 1 (K1, SPLIT):** B cards (positions 3 and 5) moved to the right half (positions 4 and 5).  
- **Step 2 (K1, BOTH_RIGHT):** B cards (positions 4 and 5) moved to the left half (positions 3 and 4).  
- **Step 3 (K2, BOTH_LEFT):** G cards (positions 1 and 2) moved to the right half (positions 1 and 6).  
- **Step 4 (K3, BOTH_RIGHT):** R cards (positions 4 and 5) moved to the left half (positions 1 and 5).  
- **Step 5 (K1, BOTH_LEFT):** B cards (positions 3 and 4) moved to the right half (positions 3 and 5).  
- **Step 6 (K3, BOTH_LEFT):** R cards (positions 1 and 2) moved to the right half (positions 2 and 3).  

**Observation:**  
The trajectory demonstrates that pressing a key consistently moves the target color’s cards to the opposite half, with SPLIT cases favoring the right half. This rule aligns with the observed transitions but requires validation in other scenarios.
