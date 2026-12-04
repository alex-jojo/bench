---
name: state-prediction-q12-h16
description: |
  Provisional Skill for Instance Q12
---

### Provisional Skill for Instance Q12

**Supported Rules:**
1. **K1 (B) - BOTH_RIGHT:** When both B cards are in positions 4–6, pressing K1 swaps the two B cards and shifts adjacent non-B cards.  
   - *Evidence:* Step 3 (before: positions 4=B26, 6=B85 → after: positions 4=B85, 6=G43).  
   - *Observation:* B26 and B85 swapped, but G67 (position 5) moved to position 6, and G43 (position 3) moved to position 6.  

2. **K1 (B) - SPLIT:** When B cards are split (one in 1–3, one in 4–6), pressing K1 swaps the first card of the left half (position 1) with the first card of the right half (position 4).  
   - *Evidence:* Step 4 (before: position 1=R79, 4=B26 → after: position 1=B85, 4=B26).  
   - *Observation:* R79 (position 1) swapped with B85 (position 5), and R92 (position 2) swapped with B26 (position 4).  

3. **K2 (G) - SPLIT:** When G cards are split (positions 2 and 4), pressing K2 swaps the B cards in positions 3 and 6.  
   - *Evidence:* Step 1 (before: positions 3=B85, 6=B26 → after: positions 3=B26, 6=B85).  

4. **K3 (R) - BOTH_LEFT:** When both R cards are in positions 1–3, pressing K3 swaps them and shifts adjacent cards.  
   - *Evidence:* Step 5 (before: positions 2=R79, 3=R92 → after: positions 1=R92, 3=R79).  

**Unresolved Cases:**  
- The exact behavior of K2 (G) when G cards are in BOTH_LEFT or BOTH_RIGHT is untested.  
- The mechanism for K1 (B) when B cards are in BOTH_LEFT is untested.  

**Applicability:**  
- Use the above rules when the two color cards of the pressed key are in known configurations (BOTH_LEFT, SPLIT, BOTH_RIGHT).  
- Avoid assumptions about untested configurations (e.g., K2 with G cards in BOTH_LEFT).  

**Trajectory Cited:** H16 (steps 1–7).
