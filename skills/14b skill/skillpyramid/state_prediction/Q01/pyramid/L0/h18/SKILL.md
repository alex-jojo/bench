---
name: state-prediction-q01-h18
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

**Supported Rules:**

- **K2 (B):**  
  - **BOTH_LEFT**: When both blue cards are in positions 1–3, pressing K2 swaps the second blue card (position 2) with position 6 and the third card (position 3) with position 2. *(Observed in step 3 of H18: B89 moved to position 6, G37 to position 2.)*  
  - **SPLIT**: When blue cards are split (one in positions 1–3, one in 4–6), pressing K2 swaps them. *(Observed in step 4 of H18: B65 and B89 swapped positions 1 and 6.)*  

- **K3 (G):**  
  - **SPLIT**: When green cards are split (e.g., positions 3 and 5), pressing K3 swaps the right green card (position 5) with position 6. *(Observed in step 1 of H18: G8 moved to position 6, R28 to position 5.)*  

**Unresolved Cases:**  
- **K1 (R)**: No consistent rule is observed for K1 in this trajectory. The only action (step 2) involved swapping R cards in the right half, but the exact mechanism (e.g., swap, rotation) remains unclear.  
- **K3 (G)**: Behavior when green cards are in the left half (BOTH_LEFT) or both in the right half (BOTH_RIGHT) is untested.  
- **K2 (B)**: Behavior when both blue cards are in the right half (BOTH_RIGHT) is untested.  

**Applicability:**  
- The rules for K2 and K3 apply to the observed configurations in H18.  
- Unresolved cases require further testing to confirm or refute potential patterns.  

**Trajectory Evidence:**  
- H18: Steps 1–5 demonstrate the above rules for K2 and K3. K1’s behavior remains ambiguous.
