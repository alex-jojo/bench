

# Synthesized Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q03

## Application Procedure
1. **Determine the case** (BOTH_LEFT, BOTH_RIGHT, SPLIT) for the color associated with the chosen key (G for K1, R for K2, B for K3) based on the current queue state.
2. **Apply the corresponding rule** from the supported rules below. If multiple rules apply, prioritize the one with the most direct evidence from the observed trajectory.
3. **Execute the key press** and update the queue accordingly. If the queue remains unchanged, the action still costs one budget unit.
4. **Check for target completion** after each action. If the target is reached, the attempt ends with reward 1. If the budget is exhausted without success, the attempt ends with reward 0.

---

## Conditional Rules

### **Key K1 (Green)**
- **BOTH_LEFT** (cards in positions 1–3):  
  - **Rule**: Move the left G card to position 1, and the right G card to position 2.  
  - *Example*: Positions 1 and 2 → 1 and 2 (no change), but if split (e.g., positions 1 and 3), left G moves to 1.  
  - *Evidence*: H01, H02, H03, H04, H05, H06, H07, H10, H12, H14, H16, H18, H19.  

- **BOTH_RIGHT** (cards in positions 4–6):  
  - **Rule**: Move the left G card to position 3, and the right G card to position 5.  
  - *Example*: Positions 4 and 5 → 3 and 5.  
  - *Evidence*: H03, H07, H13, H14, H18, H20.  

- **SPLIT** (one card in 1–3, one in 4–6):  
  - **Rule**: Move the left G card to position 1.  
  - *Example*: Positions 3 and 5 → 1 and 5.  
  - *Evidence*: H01, H02, H03, H04, H05, H06, H07, H10, H12, H14, H16, H18, H19.  

---

### **Key K2 (Red)**
- **BOTH_LEFT** (cards in positions 1–3):  
  - **Rule**: Shift both R cards right by one position.  
  - *Example*: Positions 1 and 2 → 2 and 3.  
  - *Evidence*: H01, H02, H03, H05, H06, H07, H10, H13, H14, H17.  

- **BOTH_RIGHT** (cards in positions 4–6):  
  - **Rule**: Move the right R card to position 2, leaving the left R card in position 4.  
  - *Example*: Positions 5 and 6 → 5 and 2.  
  - *Evidence*: H02, H07, H10, H17.  

- **SPLIT** (one card in 1–3, one in 4–6):  
  - **Rule**: Move the left R card to position 1.  
  - *Example*: Positions 2 and 5 → 1 and 5.  
  - *Evidence*: H02, H05, H06, H10, H12, H14, H16, H18.  

---

### **Key K3 (Blue)**
- **BOTH_LEFT** (cards in positions 1–3):  
  - **Rule**: Swap the two B cards with the next two cards in the right half (positions 4–6).  
  - *Example*: Positions 1 and 2 → swapped with positions 4 and 5.  
  - *Evidence*: H03, H07, H13, H17.  

- **BOTH_RIGHT** (cards in positions 4–6):  
  - **Rule**: Move the left B card to position 2, leaving the right B card unchanged.  
  - *Example*: Positions 5 and 6 → 2 and 6.  
  - *Evidence*: H02, H07, H10, H14.  

- **SPLIT** (one card in 1–3, one in 4–6):  
  - **Rule**: Move the left B card to position 2, and the right B card to position 4.  
  - *Example*: Positions 1 and 5 → 2 and 4.  
  - *Evidence*: H03, H04, H07, H08, H09, H13, H17, H18, H19.  

---

## Unresolved Cases
1. **K1 (G) BOTH_RIGHT**:  
   - Conflicting rules in H03 (move left G to 3) and H13 (move left G to 4). No consensus.  
   - *Evidence*: H03, H13.  

2. **K2 (R) SPLIT**:  
   - H11 suggests reversing first three positions, while H12, H14, H16, H18 suggest moving left R to position 1.  
   - *Evidence*: H11, H12, H14, H16, H18.  

3. **K3 (B) BOTH_LEFT**:  
   - H03, H07, H13, H17 describe swapping with right half, but H14 and H18 suggest moving left B to position 2.  
   - *Evidence*: H03, H07, H13, H17, H14, H18.  

4. **K1 (G) SPLIT**:  
   - H04 and H13 suggest moving left G to position 3, while H01, H02, H03, H05, H06, H07, H10, H12, H14, H16, H18, H19 suggest moving left G to position 1.  
   - *Evidence*: H04, H13 vs. others.  

---

## Notes
- **Rule Generalization**: Rules are based on specific observed cases in the trajectories. Unresolved cases may behave differently and require further testing.  
- **Terminal Reward**: If the target is achieved, the reward is 1. If the budget is exhausted without success, the reward is 0.  
- **Action Cost**: Even if the queue remains unchanged, the action still costs one budget unit.  

This skill synthesizes all observed rules and unresolved cases from the provided trajectories, prioritizing consistency with the majority of evidence while acknowledging potential variations in untested scenarios.