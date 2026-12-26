---
name: state-prediction-q01-h06
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

**Supported Rules:**

- **K1 (Red):**
  - **BOTH_LEFT**: Swaps the two red cards within the left half (positions 1–3).  
    *(Observed in step 3 of H06: [R96, R13, ...] → [R13, R96, ...].)*
  - **SPLIT**: Moves the right red card to the first position of the left half, and the left red card to the second position of the left half.  
    *(Observed in step 2 of H06: [R13, ..., R96] → [R96, R13, ...].)*

- **K2 (Blue):**
  - **SPLIT**: Swaps the two blue cards in their current split positions (e.g., positions 2 and 4).  
    *(Observed in step 1 of H06: [B1, ..., B40] → [B40, ..., B1].)*

- **K3 (Green):**
  - **SPLIT**: Swaps the two green cards and moves them to the right half (positions 4–6).  
    *(Observed in step 4 of H06: [G34, ..., G89] → [..., G89, ..., G34].)*

**Applicability:**  
These rules apply when the two cards of the key’s color are in the specified case (BOTH_LEFT, SPLIT). The observed effects are consistent across the given trajectory.

**Unresolved Cases:**  
- Effects of K1 when both red cards are in the right half (BOTH_RIGHT).  
- Effects of K2 or K3 when both cards are in the same half (BOTH_LEFT or BOTH_RIGHT).  
- SPLIT behavior for K2 or K3 in positions other than those tested (e.g., positions 1 and 6 for K2).  

**Citations:**  
- H06 steps 1–4 confirm the above rules.  
- No contradictory evidence is present in the trajectory.
