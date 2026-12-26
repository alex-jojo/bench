

```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q10

## Application Procedure
1. **Identify Card Positions**: Before pressing a key, determine the positions of the two cards of the assigned color (G for K1, B for K2, R for K3). Classify them as BOTH_LEFT (1–3), BOTH_RIGHT (4–6), or SPLIT (one in each half).
2. **Apply Rule Based on Classification**: Use the specific rule for the key-color pair and position case. If no rule applies, proceed with the default action (costs 1 action, leaves queue unchanged).
3. **Update Queue**: Execute the rearrangement as per the rule, then proceed to the next step.

## Supported Rules

### **K1 (G)**
- **BOTH_LEFT (1–3)**: Move the **second G card** to position 4, and the **first G card** to position 2.  
  *Example*: G cards at positions 1 and 2 → new positions 2 and 4.  
  *Evidence*: H01, H03, H07, H12, H15, H19.

- **BOTH_RIGHT (4–6)**: Move the **left G card** to position 5, and the **right G card** remains in position 6.  
  *Example*: G cards at positions 4 and 6 → new positions 5 and 6.  
  *Evidence*: H01, H02, H03, H12.

- **SPLIT (one in 1–3, one in 4–6)**: Move the **left G card** to position 1, and the **right G card** remains in its position.  
  *Example*: G cards at positions 3 and 4 → new positions 1 and 4.  
  *Evidence*: H01, H02, H04, H08, H12, H15, H19.

---

### **K2 (B)**
- **BOTH_LEFT (1–3)**: Swap the **rightmost B card** with the card at position 5.  
  *Example*: B cards at positions 1 and 2 → new positions 1 and 5.  
  *Evidence*: H01, H03, H06, H07, H12.

- **BOTH_RIGHT (4–6)**: Move the **leftmost B card** to position 1, shifting other cards right.  
  *Example*: B cards at positions 4 and 5 → new positions 1 and 5.  
  *Evidence*: H02, H04, H06, H12.

- **SPLIT (one in 1–3, one in 4–6)**: Swap the two B cards with positions 2 and 5.  
  *Example*: B cards at positions 3 and 6 → new positions 2 and 5.  
  *Evidence*: H01, H02, H03, H04, H05, H07, H12.  
  *Unresolved*: In H05, B cards at positions 2 and 5 remained unchanged, suggesting exceptions or context-dependent rules.

---

### **K3 (R)**
- **BOTH_LEFT (1–3)**: Swap the two R cards with positions 1 and 6.  
  *Example*: R cards at positions 1 and 2 → new positions 6 and 1.  
  *Evidence*: H01, H03, H06, H07, H12, H19.

- **BOTH_RIGHT (4–6)**: Move the **rightmost R card** to position 2, leaving the **leftmost R card** in its position.  
  *Example*: R cards at positions 5 and 6 → new positions 5 and 2.  
  *Evidence*: H03, H06, H12.

- **SPLIT (one in 1–3, one in 4–6)**: Swap the **left R card** with position 3 and the **right R card** with position 1.  
  *Example*: R cards at positions 2 and 5 → new positions 3 and 1.  
  *Evidence*: H01, H03, H06, H07, H12, H19.  
  *Unresolved*: In H05, R cards at positions 3 and 4 were swapped to 1 and 5, suggesting inconsistent behavior.

---

## Unresolved Cases

### **K1 (G)**
- **BOTH_RIGHT**: Conflicting examples in H02 (G cards at 5,6 → 4,5) and H03 (G cards at 3,4 → 4,6). Requires further testing.

### **K2 (B)**
- **SPLIT**: In H05, B cards at positions 2 and 5 remained unchanged, contradicting the rule to swap positions 2 and 5. May depend on prior states or unobserved logic.

### **K3 (R)**
- **BOTH_LEFT**: In H05, R cards at positions 2 and 3 were swapped to 1 and 2, conflicting with the rule to swap with 1 and 6. May involve additional conditions.

---

## Notes
- **Consistency**: The same key and case always apply the same rule within this instance.  
- **Terminal Reward**: A reward of 1 confirms the trajectory reached the goal, validating the rules applied in steps leading to the goal.  
- **Untested Scenarios**: Rules for **K1 BOTH_LEFT**, **K2 BOTH_LEFT/BOTH_RIGHT**, and **K3 BOTH_LEFT/BOTH_RIGHT** remain unverified.  
- **Edge Cases**: Some rules (e.g., K2 SPLIT) may vary based on initial positions, requiring further observation to resolve conflicts.
```