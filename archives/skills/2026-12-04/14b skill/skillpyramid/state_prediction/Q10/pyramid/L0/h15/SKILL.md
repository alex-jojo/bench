---
name: state-prediction-q10-h15
description: |
  Provisional Skill for Instance Q10
---

### Provisional Skill for Instance Q10

**Key Actions and Observed Rules:**

- **K1 (G):**  
  - **BOTH_RIGHT**: Moves both G cards left by one position, pushing the card before them to the end.  
    *Example: H15 Step 2: G cards at positions 5–6 → moved to 4–5; B74 (pos 4) moved to pos 6.*  
  - **SPLIT**: Moves the left G card to the front (pos 1), shifting others right.  
    *Example: H15 Step 4: G66 (pos 3) → pos 1.*  
  - **BOTH_LEFT**: Moves the first G card to the end of the left half (pos 3).  
    *Example: H15 Step 6: G96 (pos 1) → pos 3.*  

- **K2 (B):**  
  - **SPLIT**: Moves the right B card left by one position.  
    *Example: H15 Step 1: B74 (pos 5) → pos 4.*  
  - **BOTH_RIGHT**: Swaps the first two cards in the left half (pos 1–2).  
    *Example: H15 Step 5: G66 (pos 1) and R79 (pos 2) swapped.*  

- **K3 (R):**  
  - **BOTH_LEFT**: Moves both R cards to the front by swapping with the first card.  
    *Example: H15 Step 3: R57 (pos 2) and R79 (pos 3) → pos 1–2; B68 (pos 1) → pos 3.*  

**Unresolved Cases:**  
- **K2 (B)**: No observations for **BOTH_LEFT** (both B cards in left half).  
- **K3 (R)**: No observations for **SPLIT** (R cards in split positions).  

**Applicability:**  
These rules apply to the observed cases in trajectory H15. They are provisional and may require further testing to confirm consistency. The terminal reward of 0 indicates the goal was not reached within the budget, but individual steps were executed correctly.
