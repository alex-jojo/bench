---
name: state-prediction-q05-h08
description: |
  Provisional Skill for Instance Q05
---

### Provisional Skill for Instance Q05

**Observed Rules:**
- **K2 (R):**  
  - **SPLIT**: When the two red cards are in different halves, pressing K2 swaps their positions across the queue.  
    - Example: In *H08* step 1, red cards at positions 2 (R24) and 4 (R87) → after pressing K2, R87 moves to position 3, and R24 to position 5.  
  - **BOTH_RIGHT**: When both red cards are in the right half, pressing K2 swaps them to the left half.  
    - Example: In *H08* step 4, red cards at positions 1 (R24) and 3 (R87) → after pressing K2, R24 moves to position 2, and R87 to position 4.  

- **K3 (G):**  
  - **SPLIT**: When green cards are split, pressing K3 moves the right-side green card to the left and the left-side green card to the right.  
    - Example: In *H08* step 7, green cards at positions 2 (G4) and 5 (G33) → after pressing K3, G33 moves to position 1, and G4 to position 3.  

- **K1 (B):**  
  - **BOTH_LEFT**: When blue cards are both in the left half, pressing K1 moves the second blue card (farther from the front) to the right half.  
    - Example: In *H08* step 5, blue cards at positions 1 (B98) and 3 (B34) → after pressing K1, B34 moves to position 5.  
  - **BOTH_RIGHT**: When blue cards are both in the right half, pressing K1 swaps the first non-blue card in the left half with the first blue card in the right half.  
    - Example: In *H08* step 8, blue cards at positions 5 (B34) and 6 (B98) → after pressing K1, R87 (position 4) moves to position 1, and B34 moves to position 5.  

**Unresolved Cases:**  
- The exact rearrangement rules for **K1 (BOTH_LEFT)** and **K2 (BOTH_LEFT)** are partially observed but not fully confirmed.  
- No evidence yet for **K3 (BOTH_LEFT)** or **K3 (BOTH_RIGHT)**.  

**Applicability:**  
- Use the observed rules for K2 (SPLIT, BOTH_RIGHT), K3 (SPLIT), and K1 (BOTH_LEFT, BOTH_RIGHT) in future tasks.  
- Avoid assuming rules not supported by *H08* (e.g., K3 in BOTH_LEFT/RIGHT).  

**Citations:**  
- *H08* steps 1, 4, 5, 7, 8 illustrate the effects of key presses under different position cases.
