---
name: state-prediction-q03-h04
description: |
  Skill: Rearrangement Rules for Split Cases Based on Key and Color
---

### Skill: Rearrangement Rules for Split Cases Based on Key and Color

**Supported Rules:**
1. **For K3 (color B):**  
   - When both B cards are in a **split** case (one in each half), move **both cards left by one position**.  
   - *Example:* In trajectory H04, pressing K3 on split B cards (positions 3 and 6) moved B59 to position 2 and B64 to position 5.

2. **For K1 (color G):**  
   - When both G cards are in a **split** case, move the **left G card to position 3**.  
   - *Example:* In trajectory H04, pressing K1 on split G cards (positions 1 and 6) moved G47 to position 3.

3. **For K2 (color R):**  
   - When both R cards are in a **split** case, move the **left R card to position 1**.  
   - *Example:* In trajectory H04, pressing K2 on split R cards (positions 3 and 6) moved R14 to position 1.

**Applicability:**  
These rules apply only to **split** cases (one card in each half) for the respective keys. The same key and case always use the same rearrangement rule, as per the problem constraints.  

**Unresolved Cases:**  
- **Other cases (BOTH_LEFT or BOTH_RIGHT):** No evidence is provided to determine the rearrangement rules for these scenarios.  
- **Non-split cases:** The observed trajectory does not include examples where the same key is applied to BOTH_LEFT or BOTH_RIGHT configurations.  

**Citations:**  
- Trajectory H04 demonstrates the rules for K1, K2, and K3 in split cases.  
- The terminal reward (1) confirms the success of applying these rules in sequence to reach the goal.  

This skill is provisional and applies only to the observed conditions in this instance. Alternative explanations for untested cases remain possible.
