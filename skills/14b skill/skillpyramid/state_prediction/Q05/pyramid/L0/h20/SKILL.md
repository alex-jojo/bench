---
name: state-prediction-q05-h20
description: |
  Provisional Skill for Instance Q05
---

### Provisional Skill for Instance Q05

**Supported Rules:**

1. **K2 (R) - SPLIT Case:**  
   When the two red cards are split (one in positions 1–3, one in 4–6), pressing **K2** swaps them.  
   - **Evidence:** Step 3 of trajectory H20: R30 (pos 2) and R54 (pos 5) swapped after K2 press.  
   - **Unresolved:** Step 1 of H20 shows K2 with split R cards (pos 3 and 6) did **not** swap them, but this may reflect a different rule or an error in analysis (e.g., other card interactions).  

2. **K1 (B) - BOTH_RIGHT Case:**  
   When the two blue cards are in the second half (positions 4–6), pressing **K1** moves the first blue card in the second half to the front.  
   - **Evidence:** Step 5 of H20: B20 (pos 4) moved to pos 1 after K1 press.  
   - **Unresolved:** Step 2 of H20 shows K1 with split B cards (pos 1 and 4) resulted in B20 moving to pos 3, which may require further testing to confirm a distinct rule for SPLIT cases.  

3. **K3 (G) - SPLIT Case:**  
   When the two green cards are split, pressing **K3** swaps them and shifts other cards accordingly.  
   - **Evidence:** Step 4 of H20: G98 (pos 1) and G84 (pos 4) moved to pos 2 and 5 after K3 press.  
   - **Unresolved:** The exact mechanism (e.g., direct swap or interaction with other cards) is not fully clarified by this step alone.  

**Untested Possibilities:**  
- Whether K1 (B) with SPLIT cases (e.g., one B in 1–3, one in 4–6) consistently moves the second-half B card to the front.  
- Whether K3 (G) with BOTH_LEFT or BOTH_RIGHT cases has a distinct rule.  

**Conclusion:**  
Use **K2** to swap split red cards, **K1** to move the first blue card in the second half to the front, and **K3** to handle split green cards. Further testing is needed to resolve ambiguities in SPLIT cases for K1 and K3.  

**Trajectory Cited:** H20 (steps 3, 4, 5).
