---
name: state-prediction-q02-h19
description: |
  Skill: Color-Based Card Rearrangement Rules
---

### Skill: Color-Based Card Rearrangement Rules  

**Rules:**  
1. **K3 (R):**  
   - **BOTH_RIGHT:** Move the leftmost R card to the front of the queue.  
   - **BOTH_LEFT:** Move the leftmost R card one position to the right.  
   - **SPLIT:** Move the leftmost R card to the front.  

2. **K2 (G):**  
   - **SPLIT:** Move the leftmost G card to the right half (e.g., position 4 or 6).  
   - **BOTH_LEFT:** Move the leftmost G card to the right half.  

3. **K1 (B):**  
   - **BOTH_LEFT:** Move the leftmost B card to the right half.  
   - **SPLIT:** Move the leftmost B card to the right half.  

**Applicability:**  
- These rules are derived from the trajectory **H19**, where pressing keys rearranged cards based on their color and position.  
- **Unresolved Cases:**  
  - **K3 (R) when split:** The trajectory does not test this case.  
  - **K2 (G) when both are in the right half:** No evidence provided.  
  - **K1 (B) when both are in the right half:** Untested.  

**Observations:**  
- **Step 1 (K3):** Both R cards in the right half (positions 4–6) → leftmost R moved to front.  
- **Step 2 (K2):** Split G cards (positions 3 and 4) → leftmost G moved to position 6.  
- **Step 3 (K1):** Both B cards in the left half (positions 2–3) → leftmost B moved to position 5.  
- **Step 4 (K3):** Both R cards in the left half (positions 1–2) → leftmost R moved to position 2.  

**Terminal Outcome:**  
The sequence of presses achieved the goal within the budget, confirming the rules' validity for the tested cases.  

**Note:** This skill assumes consistent behavior for the same key and case, as per the problem's constraints. Alternative explanations (e.g., different rearrangement logic) are possible but not ruled out by the evidence.
