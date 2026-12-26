---
name: state-prediction-q03-h12
description: |
  Provisional Skill for Instance Q03
---

### Provisional Skill for Instance Q03

**Observed Rules:**

1. **K2 (inspects R):**  
   - **Split Case (R cards in positions 1–3 and 4–6):**  
     Moves the leftmost R to the front (position 1) and swaps the first two elements of the queue.  
     *Evidence:*  
     - Step 1: `["G80","G56","R24",...]` → `["R24","G80","G56",...]` (R24 at position 3 → front; G80 and G56 swapped).  
     - Step 4: `["G56","B34","R24",...]` → `["R24","G56","B34",...]` (R24 at position 3 → front; G56 and B34 swapped).  

   - **Untested Case:**  
     Behavior when R cards are both in the left half (BOTH_LEFT) or both in the right half (BOTH_RIGHT).  

2. **K3 (inspects B):**  
   - **BOTH_RIGHT Case (B cards in positions 4–6):**  
     Swaps the first B in the right half (position 4) with position 2.  
     *Evidence:*  
     - Step 2: `["R24","G80","G56","B34",...]` → `["R24","B34","G56","G80",...]` (B34 at position 4 → position 2; G80 at position 2 → position 4).  

   - **Untested Case:**  
     Behavior when B cards are split or both in the left half.  

3. **K1 (inspects G):**  
   - **Split Case (G cards in positions 1–3 and 4–6):**  
     Moves the leftmost G to the front (position 1) and swaps the first and third elements.  
     *Evidence:*  
     - Step 3: `["R24","B34","G56","G80",...]` → `["G56","B34","R24","G80",...]` (G56 at position 3 → front; R24 at position 1 → position 3).  

   - **Untested Case:**  
     Behavior when G cards are both in the left or right half.  

**Unresolved Cases:**  
- No evidence for K2 when R cards are BOTH_LEFT or BOTH_RIGHT.  
- No evidence for K3 when B cards are split or BOTH_LEFT.  
- No evidence for K1 when G cards are BOTH_LEFT or BOTH_RIGHT.  

**Applicability:**  
These rules apply to the observed conditions in trajectory H12. Other scenarios require further testing.  

**Terminal Outcome:**  
The goal was not reached (reward 0), but intermediate steps align with the provisional rules.
