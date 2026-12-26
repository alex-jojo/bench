---
name: state-prediction-q12-h02
description: |
  **Provisional Skill:**
---

**Provisional Skill:**

When pressing a key (K1, K2, or K3) associated with a color (B, G, or R), the two cards of that color are rearranged based on their positions in the queue:  
- **BOTH_LEFT**: If both cards are in positions 1–3, swap them to the leftmost positions (positions 1 and 2).  
- **BOTH_RIGHT**: If both cards are in positions 4–6, swap them to the rightmost positions (positions 5 and 6).  
- **SPLIT**: If one card is in positions 1–3 and the other in 4–6, swap them between halves (e.g., move the first half card to the second half and vice versa).  

**Observed Rules:**  
1. **K2 (G)**: Split cards (G50 at 3, G2 at 5) were moved to positions 5 and 6 (both in second half).  
2. **K3 (R)**: BOTH_LEFT (R44 at 2, R18 at 3) → swapped to positions 1 and 3.  
3. **K1 (B)**: Split cards (B11 at 3, B19 at 4) → moved to positions 4 and 5 (both in second half).  

**Unresolved Cases:**  
- The **SPLIT** rule for K1 (B) in step 4 (B11 at 3, B19 at 4) resulted in both cards moving to the second half, which contradicts the "swap between halves" expectation.  
- The **BOTH_RIGHT** rule for K1 (B) in step 5 (B11 at 4, B19 at 5) led to a split again, suggesting inconsistent behavior for split cases.  

**Tested Possibility:**  
- The rule that **BOTH_LEFT** swaps cards to the leftmost positions (positions 1 and 2) holds for K3 (R) in steps 2 and 3.  

**Untested Possibility:**  
- Whether **SPLIT** always swaps cards to opposite halves (e.g., first half card to second and vice versa) remains unconfirmed, as step 1 and 4 show both cards moving to the second half.  

**Final Note:**  
The skill is based on observed patterns, but the split rule's exact behavior is ambiguous, requiring further evidence.
