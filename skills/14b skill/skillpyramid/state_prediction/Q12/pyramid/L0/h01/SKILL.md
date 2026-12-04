---
name: state-prediction-q12-h01
description: |
  Provisional Skill for Instance Q12
---

### Provisional Skill for Instance Q12

**Observed Rules:**

1. **K2 (G) - BOTH_RIGHT:**  
   When both G cards are in positions 4–6 (BOTH_RIGHT), pressing K2 moves the G card in position 4 to position 5 and the G card in position 6 remains in position 6.  
   - *Evidence:* Step 3 (before: G81 at 4, G52 at 6 → after: G52 at 5, G81 at 6).

2. **K3 (R) - SPLIT:**  
   When the two R cards are split (one in 1–3, one in 4–6), pressing K3 moves the R card in the back half (4–6) to position 4 and swaps it with the G card in position 4.  
   - *Evidence:* Step 1 (before: R58 at 2, R19 at 5 → after: R19 at 4, G81 at 6).

3. **K1 (B) - BOTH_LEFT:**  
   When both B cards are in positions 1–3 (BOTH_LEFT), pressing K1 swaps the card in position 2 with the card in position 4.  
   - *Evidence:* Step 2 (before: R58 at 2, G81 at 4 → after: R19 at 2, R58 at 4).

**Unresolved Cases:**  
- **K1 (B) - SPLIT:** The effect of pressing K1 when B cards are split (e.g., step 4) is not fully determined. The B cards moved, but the exact rule (e.g., swapping, shifting) remains unclear.  
- **K2 (G) - SPLIT:** The effect of pressing K2 when G cards are split (e.g., step 5) is not confirmed. The G card in position 6 moved to position 3, but the mechanism is untested in other cases.  
- **K3 (R) - BOTH_LEFT/RIGHT:** No observations for K3 when R cards are in BOTH_LEFT or BOTH_RIGHT.  

**Applicability:**  
Use the observed rules for their specific conditions. Avoid assuming generalizations beyond the tested cases (e.g., K2’s effect on split G cards). Unresolved cases require further testing.  

**Trajectory Reference:**  
- *Step 1 (H01):* K3 (R) with SPLIT → R19 moved to position 4.  
- *Step 2 (H01):* K1 (B) with BOTH_LEFT → positions 2 and 4 swapped.  
- *Step 3 (H01):* K2 (G) with BOTH_RIGHT → G81 moved to position 5.
