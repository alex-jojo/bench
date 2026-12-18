---
name: state-prediction-q11-h10
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**
1. **K2 (G) - Split Case (One G in Left, One in Right):**  
   - **Rule:** Move the right G card to the end of the queue (position 6), leaving the left G card in its original position.  
   - **Applicability:** Observed in step 1 (initial G positions 1 and 4 → after G positions 1 and 6).  
   - **Unresolved:** No further evidence for other split cases (e.g., G in positions 2 and 5).

2. **K1 (R) - Both Left Case (R in Positions 1–3):**  
   - **Rule:** Swap the two blue cards in the right half (positions 4–6).  
   - **Applicability:** Observed in steps 2 and 3 (R positions 2 and 3 → blue cards at 4 and 5 swapped to 4 and 6).  
   - **Unresolved:** No evidence for other cases (e.g., R in positions 1–2 or split).

3. **K3 (B) - Both Right Case (B in Positions 4–6):**  
   - **Rule:** Move the left B card to position 3 and the right B card to position 5.  
   - **Applicability:** Observed in step 4 (B positions 4 and 6 → after B positions 3 and 5).  
   - **Unresolved:** No evidence for other cases (e.g., B in positions 5–6 or split).

**Observations:**
- **Trajectory H10 (ID: H10):**  
  - K2 (G) in split case moved G85 (position 4) to position 6.  
  - K1 (R) in both-left case swapped blue cards in the right half.  
  - K3 (B) in both-right case rearranged B cards to positions 3 and 5.  
- **Terminal Outcome:** Goal not reached (reward 0). Final queue: `["G56","G85","B54","R93","R24","B90"]` vs. goal `["G56","R24","B90","R93","B54","G85"]`.  

**Unresolved Cases:**  
- Rules for K1 (R) in split or both-right cases.  
- Rules for K3 (B) in split or both-left cases.  
- Rules for K2 (G) in both-left or both-right cases.  

**Notes:**  
- Actions that leave the queue unchanged still cost one action.  
- The same key and case always apply the same rule.  
- The trajectory does not confirm whether the rules generalize beyond observed cases.
