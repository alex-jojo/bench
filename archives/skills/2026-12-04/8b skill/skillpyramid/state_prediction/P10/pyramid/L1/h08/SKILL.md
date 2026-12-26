---
name: state-prediction-p10-h08
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 with shared toggle operation
---

### Skill: Transition Rules for Glyphs g1, g2, g3

#### **g1 Rule**
- **Condition**: Clicking a g1 cell.
- **Action**: Toggle the cell's value (0 ↔ 1) **regardless of its state**.
- **Evidence**: 
  - Step 2: Clicking B (g1, value 1) → B toggled to 0.
  - Step 4: Clicking B (g1, value 0) → B toggled to 1.
- **Uncertainty**: No evidence for g1 behavior when the cell is 1 (other than toggling, which is consistent).

#### **g2 Rule**
- **Condition**: Clicking a g2 cell.
- **Action**: Toggle the cell's value **only if it was 0 before the click**.
- **Evidence**: 
  - Step 5: Clicking F (g2, value 0) → F toggled to 1.
- **Uncertainty**: No evidence for g2 behavior when the cell is 1 (could toggle or have no effect).

#### **g3 Rule**
- **Condition**: Clicking a g3 cell.
- **Action**: Toggle the cell's value **and the cell to its left** (if within bounds).
- **Evidence**: 
  - Step 1: Clicking C (g3, value 0) → C and B toggled (0→1).
  - Step 3: Clicking I (g3, value 1) → I and B toggled (1→0).
- **Uncertainty**: The left neighbor of I is H, not B. This suggests an untested possibility that the rule may involve diagonal or other neighbors, but the evidence only shows B toggling, which is not adjacent to I. This could be an anomaly or an unobserved rule.

---

### Application Procedure
1. **For g1**: [reuse skill: toggle-cell-value | when: clicking g1 cell | provides: toggle cell]  
   Toggle the clicked cell's value (0 ↔ 1).
2. **For g2**:  
   - Check if the clicked cell was 0 before the click.  
   - If yes: [reuse skill: toggle-cell-value | when: clicking g2 cell | provides: toggle cell]  
     Toggle the clicked cell's value (0 ↔ 1).  
   - If no: Leave the cell unchanged.
3. **For g3**:  
   - [reuse skill: toggle-cell-value | when: clicking g3 cell | provides: toggle cell]  
     Toggle the clicked cell's value (0 ↔ 1).  
   - If the cell has a left neighbor (column > 1), toggle the left neighbor's value (0 ↔ 1).

**Unresolved Cases**:  
- The rule for g3 when the cell is 1 (step 3) involves toggling B, which is not adjacent to I. This could indicate an untested rule (e.g., toggling diagonally or other neighbors) or an error in observation. No further evidence is available to resolve this ambiguity.
