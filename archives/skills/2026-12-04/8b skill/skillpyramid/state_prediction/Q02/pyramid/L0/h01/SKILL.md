---
name: state-prediction-q02-h01
description: |
  Skill: Key Press Rearrangement Rules for Specific Cases
---

### Skill: Key Press Rearrangement Rules for Specific Cases

**Supported Rules:**
1. **K1 (B) in BOTH_LEFT:** When both B cards are in positions 1–3, pressing K1 swaps the two G cards in positions 2 and 5.  
   - *Evidence:* In trajectory H01, pressing K1 on the initial state (B cards at positions 1 and 3) swapped G cards at positions 2 (G79 → G68) and 5 (G68 → G79).  

2. **K2 (G) in SPLIT:** When G cards are split (one in 1–3, one in 4–6), pressing K2 swaps the two R cards in positions 3 and 6.  
   - *Evidence:* In step 2, pressing K2 swapped R cards at positions 3 (B5 → R44) and 6 (R44 → B5). In step 5, pressing K2 again swapped R cards at positions 3 (G79 → R18) and 6 (R44 → R18).  

3. **K3 (R) in SPLIT:** When R cards are split (one in 1–3, one in 4–6), pressing K3 swaps the two G cards in positions 2 and 5.  
   - *Evidence:* In step 3, pressing K3 swapped G cards at positions 2 (G68 → G79) and 5 (G79 → G68). In step 4, pressing K3 again swapped G cards at positions 2 (G68 → G79) and 5 (G79 → G68).  

**Unresolved Cases:**  
- **K1 in SPLIT or BOTH_RIGHT:** No evidence provided to determine the effect of K1 in these cases.  
- **K2 in BOTH_LEFT or BOTH_RIGHT:** No evidence provided to determine the effect of K2 in these cases.  
- **K3 in BOTH_LEFT or BOTH_RIGHT:** No evidence provided to determine the effect of K3 in these cases.  

**Notes:**  
- The rules are derived from a single trajectory (H01) and may not generalize to other scenarios.  
- The same key and case always use the same rearrangement rule, as observed in H01.  
- The terminal reward (0) indicates the goal was not achieved within the budget, but the steps taken provide partial evidence for the rules.  

**Example:**  
Pressing K1 (B) when both B cards are in positions 1–3 swaps the two G cards in positions 2 and 5. This rule is supported by the first step of H01.
