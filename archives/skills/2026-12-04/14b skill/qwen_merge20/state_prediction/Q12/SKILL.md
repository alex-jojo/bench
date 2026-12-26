

# Synthesized Skill for Instance Q12

## Application Procedure
1. **Pre-Press Analysis**:  
   - Identify the current positions of the two cards of the color assigned to the chosen key (K1: B, K2: G, K3: R).  
   - Determine if the cards are in **BOTH_LEFT** (positions 1–3), **BOTH_RIGHT** (positions 4–6), or **SPLIT** (one in each half).  

2. **Action Selection**:  
   - Use the rules below based on the observed configuration.  
   - Avoid assumptions for untested configurations (see **Unresolved Cases**).  

3. **Post-Action Validation**:  
   - Confirm the action matches the observed behavior for the tested case.  
   - If the action fails to achieve the goal, retry with alternative strategies for untested configurations.  

---

## Conditional Rules

### **K1 (B - Blue)**
- **BOTH_LEFT** (both B cards in positions 1–3):  
  - Swap the card in **position 2** with **position 4** (e.g., H01, H02).  
  - Rotate the left half (positions 1–3) **left once** (e.g., H02, H19).  
- **BOTH_RIGHT** (both B cards in positions 4–6):  
  - Swap the two B cards and shift adjacent cards (e.g., H16, H18).  
  - Rotate the right half (positions 4–6) **left once** (e.g., H19).  
- **SPLIT** (one B in left, one in right):  
  - Swap **positions 1 and 5** (e.g., H05).  
  - Move the right B to **position 4** (e.g., H11).  
  - Swap the left B with position 1 and the right B with position 4 (e.g., H16).  

**Unresolved Cases**:  
- No consistent rule for **K1 (BOTH_LEFT)** or **K1 (SPLIT)** in all sources.  
- Uncertainty in whether **K1 (SPLIT)** involves swapping, shifting, or rotating.  

---

### **K2 (G - Green)**
- **BOTH_LEFT** (both G cards in positions 1–3):  
  - Swap **positions 1 and 2** (e.g., H03).  
  - Rotate the left half (positions 1–3) **right once** (e.g., H19).  
- **BOTH_RIGHT** (both G cards in positions 4–6):  
  - Move the **leftmost G to position 1** (e.g., H01, H09, H12).  
  - Swap **positions 1 and 4** (e.g., H20).  
- **SPLIT** (one G in left, one in right):  
  - Swap **positions 3 and 6** (e.g., H03).  
  - Swap **positions 1 and 5** (e.g., H05).  
  - Swap **positions 3 and 4** (e.g., H20).  

**Unresolved Cases**:  
- No consistent rule for **K2 (SPLIT)** across all configurations (e.g., positions 2–5 vs. 3–4).  
- No evidence for **K2 (BOTH_LEFT)** beyond limited cases (H03, H19).  

---

### **K3 (R - Red)**
- **BOTH_LEFT** (both R cards in positions 1–3):  
  - Swap **positions 1 and 3** (e.g., H05).  
  - Shift both R cards **right by one** (e.g., H09).  
- **BOTH_RIGHT** (both R cards in positions 4–6):  
  - Swap **positions 1 and 6** (e.g., H03).  
  - Move the **rightmost R to position 1** (e.g., H12).  
- **SPLIT** (one R in left, one in right):  
  - Move the **right R to position 5** (e.g., H01).  
  - Swap the **right R with position 5** (e.g., H08).  
  - Move the **right R to the end (position 6)** (e.g., H10, H12).  

**Unresolved Cases**:  
- No evidence for **K3 (BOTH_RIGHT)** or **K3 (SPLIT)** in all configurations.  
- Conflicting rules for **K3 (SPLIT)**: moving to position 5 vs. swapping with position 5.  

---

## Applicability & Caveats
- **Use Observed Rules**: Apply the above rules **only** for the tested configurations (e.g., K2 (BOTH_RIGHT) → move leftmost G to front).  
- **Avoid Assumptions**: Do not generalize untested scenarios (e.g., K1 (SPLIT) or K3 (BOTH_LEFT)).  
- **Conflict Resolution**: If two rules apply to the same configuration, prioritize the one with **most evidence** (e.g., H12 for K2 (BOTH_RIGHT) over H03).  
- **Unresolved Cases**:  
  - **K1 (BOTH_LEFT/SPLIT)**: No consensus on behavior (H02 vs. H16).  
  - **K2 (SPLIT/BOTH_LEFT)**: Inconsistent rules (H03 vs. H20).  
  - **K3 (BOTH_LEFT/BOTH_RIGHT)**: No tested examples (H05 vs. H12).  

---

## Trajectory Evidence
- **Confirmed Rules**:  
  - K2 (BOTH_RIGHT): Move leftmost G to front (H01, H09, H12).  
  - K3 (SPLIT): Move right R to position 5 (H01, H10).  
  - K1 (BOTH_LEFT): Swap position 2 with 4 (H01, H02).  
- **Unconfirmed Rules**:  
  - K2 (SPLIT): Multiple actions (swap 3–6, 1–5, 3–4) based on split positions.  
  - K3 (BOTH_LEFT): Rotate left half (H02) vs. swap 1–3 (H05).  

---

## Final Notes
This skill is derived from **20 independent trajectories** for Q12. While the rules for tested configurations are consistent, **unresolved cases** require further experimentation. Always verify the card positions before applying a rule, and treat failed actions as evidence to refine future decisions.