

# Skill for Instance Q04: Key-Color Rearrangement

## Application Procedure

1. **Identify the color of the key** (K1=R, K2=G, K3=B).
2. **Determine the case** (BOTH_LEFT, BOTH_RIGHT, or SPLIT) based on the positions of the two cards of the color:
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in each half.
3. **Execute the corresponding action** based on the key and case:
   - **BOTH_LEFT/BOTH_RIGHT**: Swap the two cards of the color.
   - **SPLIT**: Move the **right card** of the color to the **front** and the **left card** to the **end** (for K2 and K3). For K1, move the right card to the front and the left to the end, but exceptions exist.
4. **Check if the goal is reached** (all target cards in correct positions). If so, end the attempt with reward 1. Otherwise, continue until budget is exhausted.

---

## Conditional Rules

### **K1 (R)**
- **BOTH_LEFT**: Swap the two R cards in positions 1–3.
- **SPLIT**: Move the **right R card to the front** and the **left R card to the end**.  
  - **Exception**: In some cases (e.g., H01), this may not align with the observed outcome, indicating possible inconsistency.

### **K2 (G)**
- **BOTH_LEFT**: Swap the two G cards in positions 1–3.
- **SPLIT**: Move the **right G card to the front** and the **left G card to the end**.  
  - **Exception**: In H01's step 4, the left G card (position 1) remained in the front, and the right G card (position 5) moved to position 4, contradicting the rule.

### **K3 (B)**
- **BOTH_LEFT**: Swap the two B cards in positions 1–3.
- **SPLIT**: Move the **right B card to the front** and the **left B card to the end**.  
  - **Exception**: In H03's step 4, the B cards were split but did not fully align with the rule, suggesting alternative behavior.

---

## Unresolved Cases

1. **K1 (R) SPLIT**: The rule for moving the right R to the front and left to the end is supported by H02 but contradicted in H01. This indicates a possible exception or inconsistent behavior.
2. **K2 (G) SPLIT**: The rule for moving the right G to the front and left to the end is supported by H02 and H04 but contradicted in H01's step 4.
3. **K3 (B) SPLIT**: The rule for moving the right B to the front and left to the end is supported by H02 and H04 but contradicted in H03's step 4.
4. **BOTH_LEFT/BOTH_RIGHT**: In some cases (e.g., H01's step 4), pressing a key when the cards are in the same half may not change the queue, but the action still costs a budget point.

---

## Notes

- **Action Cost**: Pressing a key always costs one action, even if the queue remains unchanged.
- **Goal Check**: Reaching the recorded target (exact card positions) ends the attempt with reward 1. Otherwise, the budget is exhausted, and reward is 0.
- **Consistency**: The rules for K2 and K3 in SPLIT cases are supported by multiple sources, but exceptions exist in some trajectories. The rule for K1 in SPLIT is less consistent and requires further testing.

---

## Citations

- **H01**: Confirms K3 (B) and K2 (G) rules but notes exceptions in step 4.
- **H02**: Supports K2 (G) and K3 (B) split rules.
- **H04**: Describes consistent behavior for K2 (G) and K3 (B) split cases.
- **H05**: Mentions K1 (R) split rules but notes ambiguous outcomes.
- **H01, H03, H09**: Highlight exceptions in specific steps, indicating potential inconsistencies.