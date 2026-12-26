

# Skill for Instance Q04: Card Rearrangement Rules

## Application Procedure

1. **Pre-Action Analysis**:  
   Before each press, identify the positions of the two cards of the inspected color (R, G, or B) in the queue. Use this to determine the **branch**:
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in positions 1–3, the other in 4–6.

2. **Rule Application**:  
   Apply the rule for the chosen key and branch (see **Conditional Rules** below). If no rule is supported for the branch, avoid assuming behavior (see **Unresolved Cases**).

3. **Post-Action Check**:  
   After executing a rule, verify the queue state matches the expected rearrangement. If the goal is reached, terminate with reward 1. If the budget is exhausted, terminate with reward 0.

---

## Conditional Rules

### **K1 (Red)**  
- **BOTH_LEFT**:  
  - **Rule**: Swap positions **4 ↔ 5** (H03, H19).  
  - *Evidence*: Confirmed in H03 and H19.  
- **BOTH_RIGHT**:  
  - **Rule**: Swap positions **1 ↔ 6** (H05, H07, H12, H15).  
  - *Evidence*: Observed in multiple trajectories (e.g., H05, H12).  
- **SPLIT**:  
  - **Rule**: Move the **right R card to position 1** and the **left R card to position 4** (H13, H17).  
  - *Evidence*: Confirmed in H13 and H17.  

### **K2 (Green)**  
- **BOTH_LEFT**:  
  - **Rule**: Swap positions **2 ↔ 4** (H01, H05, H07, H10, H11, H17, H20).  
  - *Evidence*: Consistent across multiple sources.  
- **BOTH_RIGHT**:  
  - **Rule**: Move the **rightmost G card to position 1** and the **leftmost G card to position 5** (H01, H13).  
  - *Evidence*: Observed in H01 and H13.  
- **SPLIT**:  
  - **Rule**: Swap positions **3 ↔ 6** (H11, H15, H16, H20).  
  - *Evidence*: Confirmed in H11, H15, and H20.  

### **K3 (Blue)**  
- **BOTH_LEFT**:  
  - **Rule**: Swap positions **1 ↔ 3** (H01, H19).  
  - *Evidence*: Confirmed in H01 and H19.  
- **BOTH_RIGHT**:  
  - **Rule**: Swap positions **3 ↔ 4** and **5 ↔ 6** (H17, H20).  
  - *Evidence*: Observed in H17 and H20.  
- **SPLIT**:  
  - **Rule**: Swap positions **4 ↔ 6** (H04, H08, H15, H16, H18, H19).  
  - *Evidence*: Consistent across multiple sources.  

---

## Unresolved Cases

1. **K1 (Red)**:  
   - **BOTH_LEFT**: Conflicting rules (H06: rotate right half left once vs. H03: swap 4 ↔ 5).  
   - **BOTH_RIGHT**: Inconsistent behavior in H14 (move right half first element to end).  

2. **K2 (Green)**:  
   - **BOTH_RIGHT**: H02 and H06 show inconsistent behavior (e.g., shift right vs. move to position 1).  
   - **SPLIT**: H03 and H09 suggest different rules (swap 3 ↔ 4 and 5 ↔ 6 vs. rotate 3–6 to [4,5,6,3]).  

3. **K3 (Blue)**:  
   - **BOTH_LEFT**: H07 and H12 propose different rules (swap 2 ↔ 3 vs. rotate first three left once).  
   - **BOTH_RIGHT**: H05 and H19 suggest conflicting actions (swap 2 ↔ 3 and 4 ↔ 5 vs. swap 3 ↔ 4 and 5 ↔ 6).  

4. **General Ambiguity**:  
   - No rules are confirmed for **K1/SPLIT** (e.g., H04 and H09 suggest rotation, but H13 and H17 propose moving R cards).  
   - **K2/BOTH_LEFT** in H08 and H16 suggest alternate actions (swap 3 ↔ 6 vs. move left G to 6 and right to 5).  

---

## Notes

- **Conflicts**: Where rules conflict (e.g., K1/BOTH_LEFT), prioritize the most frequently observed rule (e.g., swap 4 ↔ 5 over rotation).  
- **Unresolved Cases**: Avoid assumptions for untested branches (e.g., K1/BOTH_LEFT, K3/BOTH_LEFT).  
- **Terminal Reward**: A reward of 1 confirms success via the rules; a reward of 0 indicates the budget was exhausted without reaching the goal.  

**Trajectory Evidence**: Rules are derived from trajectories H01–H20, with unresolved cases marked where evidence is insufficient or conflicting.