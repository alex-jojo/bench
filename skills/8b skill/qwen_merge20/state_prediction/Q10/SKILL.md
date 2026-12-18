

# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q10

## Application Procedure
1. **Identify Card Positions**: Before pressing a key, determine the positions of the two cards of the assigned color (G for K1, B for K2, R for K3).
2. **Classify Case**: 
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in 1–3, one in 4–6.
3. **Apply Rule**: Use the corresponding rule for the key and case. If the case is unresolved, proceed with caution and consider alternative patterns.

---

## Supported Rules

### **K1 (G)**
- **BOTH_LEFT**: Move the second G card to position 4.  
  - *Example*: G cards at 1 and 2 → G card at 2 moves to 4 (e.g., H03, step 2).
- **BOTH_RIGHT**: Move the left G card to position 5, right G remains at 6.  
  - *Example*: G cards at 4 and 6 → G card at 4 moves to 5 (H01, step 2).
- **SPLIT**: Move the left G card to position 1.  
  - *Example*: G cards at 3 and 6 → G card at 3 moves to 1 (H04, step 2).  
  - *Note*: Inconsistent behavior observed in H04 (step 4), where G cards at 2 and 6 remained unchanged. Further testing required.

### **K2 (B)**
- **BOTH_LEFT**: Move the right B card to position 5.  
  - *Example*: B cards at 1 and 2 → B card at 2 moves to 5 (H03, step 1).
- **BOTH_RIGHT**: Move the left B card to position 1.  
  - *Example*: B cards at 4 and 5 → B card at 4 moves to 1 (H02, step 1).
- **SPLIT**: Swap the two B cards within their halves.  
  - *Example*: B cards at 3 and 6 → B card at 3 moves to 2, B card at 6 moves to 5 (H01, step 1).  
  - *Note*: Inconsistent behavior observed in H04 (step 5), where B cards at 2 and 5 remained unchanged. Further testing required.

### **K3 (R)**
- **BOTH_LEFT**: Move the left R card to position 6, right R card to position 2.  
  - *Example*: R cards at 1 and 3 → R card at 1 moves to 6, R card at 3 moves to 2 (H01, step 3).
- **BOTH_RIGHT**: Move the right R card to position 2, left R card remains.  
  - *Example*: R cards at 5 and 6 → R card at 6 moves to 2 (H06, step 1).
- **SPLIT**: Swap the left R card with position 3 and the right R card with position 1.  
  - *Example*: R cards at 2 and 5 → R card at 2 moves to 3, R card at 5 moves to 1 (H07, step 2).  
  - *Note*: In H09, R cards at 4 and 6 moved to 2 and 4, suggesting potential variation in rules.

---

## Unresolved Cases

### **K1 (G)**
- **SPLIT**: In H04 (step 4), pressing K1 on split G cards (positions 2 and 6) had no effect, contradicting the rule of moving the left G to position 1. This may indicate an exception or untested rule.

### **K2 (B)**
- **SPLIT**: In H04 (step 5), pressing K2 on split B cards (positions 2 and 5) had no effect, conflicting with the rule of swapping within halves. Further testing required.
- **BOTH_LEFT/BOTH_RIGHT**: No consistent rules observed for these cases in H04 and H18.

### **K3 (R)**
- **SPLIT**: In H09, pressing K3 on split R cards (positions 4 and 6) resulted in the left R moving to position 2 instead of 3, suggesting a potential rule variation.
- **BOTH_LEFT/BOTH_RIGHT**: No observed cases for these scenarios in H04 and H18.

---

## Notes
- **Consistency**: The same key and case consistently apply the same rule within the instance, as observed in H01–H03 and H07.
- **Evidence**: Rules are validated by examples from the trajectories, but unresolved cases require further testing.
- **Terminal Reward**: A reward of 1 confirms the trajectory reached the goal, validating the applied rules in steps 1–5 of H01 and H17. A reward of 0 indicates the goal was not achieved within the budget, but this does not invalidate the rules for observed cases.

---

## Conclusion
This skill provides a structured approach to applying rearrangement rules for K1, K2, and K3 based on observed patterns. For unresolved cases, further experimentation is recommended to confirm or refine the rules.