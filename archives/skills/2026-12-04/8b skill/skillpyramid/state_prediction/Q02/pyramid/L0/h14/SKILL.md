---
name: state-prediction-q02-h14
description: |
  Skill: Observed Key Press Rules and Unresolved Cases
---

### Skill: Observed Key Press Rules and Unresolved Cases

**Supported Rules:**
1. **K1 (B):**  
   - **BOTH_RIGHT:** When both B cards are in positions 4–6, pressing K1 moves them to positions 3–4 (left half).  
     *Example:* Step 3: Before `["R79","G58","R63","B52","B99","G43"]` (B at 4 and 5), after becomes `["R79","G58","B52","B99","G43","R63"]` (B at 3 and 4).  
   - **SPLIT:** When one B is in the left half (1–3) and one in the right (4–6), pressing K1 moves the left B to the right half.  
     *Example:* Step 2: Before `["G58","R63","B52","R79","B99","G43"]` (B at 3 and 5), after becomes `["R79","G58","R63","B52","B99","G43"]` (B at 4 and 5).  

2. **K2 (G):**  
   - **BOTH_RIGHT:** When both G cards are in positions 4–6, pressing K2 moves them to positions 1 and 6.  
     *Example:* Step 1: Before `["R63","B52","R79","B99","G58","G43"]` (G at 5 and 6), after becomes `["G58","R63","B52","R79","B99","G43"]` (G at 1 and 6).  
   - **SPLIT:** When G cards are split (one in 1–3, one in 4–6), pressing K2 leaves the queue unchanged.  
     *Example:* Step 4: Before `["R79","G58","B52","B99","G43","R63"]` (G at 2 and 5), after remains the same.  

3. **K3 (R):**  
   - **BOTH_LEFT:** When both R cards are in positions 1–3, pressing K3 swaps them to positions 1 and 2.  
     *Example:* Step 5: Before `["R79","G58","R63","B99","G43","B52"]` (R at 1 and 3), after becomes `["R63","R79","G58","B99","G43","B52"]` (R at 1 and 2).  

**Unresolved Cases:**  
- **K2 (G) when SPLIT:** The observed outcome (no change) may not generalize. Other rules (e.g., swapping or moving specific cards) could apply in different contexts.  
- **K3 (R) when SPLIT or BOTH_RIGHT:** No examples exist to determine the rule for these cases.  
- **K1 (B) when BOTH_LEFT:** No observed steps for this case, so rules are untested.  

**Applicability:** These rules apply to the recorded trajectory (H14) and the specific cases observed. Other scenarios may require further experimentation.
