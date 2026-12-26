---
name: state-prediction-p10-h03
description: |
  Skill for Instance P10 with shared toggle operation
---

# Skill for Instance P10

## Glyph g1
**Observed Behavior**:  
- Clicking a **0** on g1 toggles the cell to **1** (e.g., steps 1 and 3).  
- Clicking a **0** on g1 in step 5 had **no effect**, contradicting the earlier pattern. This inconsistency suggests either an untested edge case (e.g., proximity to other 1s) or a potential error in the trajectory.  

**Application Rule**:  
- When clicking a **0** on g1, [reuse skill: toggle-cell-value | when: cell value is 0 | provides: toggle cell to 1].  
- **Unresolved**: The lack of effect in step 5 (B=0) remains unexplained. Further data is needed to confirm whether this is a rule exception or an observation error.

---

## Glyph g2  
**Observed Behavior**:  
- Clicking toggles the cell’s value regardless of its state (0→1 or 1→0).  
  - Example: Step 2 (G=0→1), step 7 (G=1→0).  

**Application Rule**:  
- When clicking any cell with glyph **g2**, [reuse skill: toggle-cell-value | when: any cell state | provides: toggle cell value (0↔1)].  
- **No exceptions observed** in the trajectory.

---

## Glyph g3  
**Observed Behavior**:  
- Clicking a **0** on g3 toggles the **cell and its left neighbor** (e.g., step 4: C=0→1, B=0→1).  
- Clicking a **1** on g3 toggles the **cell and its up neighbor** (e.g., step 6: I=1→1, G=1→0). However, this does not align with the expected up neighbor (F=1→1). The change in G (column 1) suggests an alternative pattern, possibly **cell and the cell two positions to the left** (I→G). This is speculative and requires further validation.  

**Application Rule**:  
- When clicking a **0** on g3, [reuse skill: toggle-cell-value | when: cell value is 0 | provides: toggle cell to 1], then toggle the **left neighbor**.  
- When clicking a **1** on g3, [reuse skill: toggle-cell-value | when: cell value is 1 | provides: toggle cell to 0], then toggle the **cell two positions to the left** (e.g., I→G).  
- **Unresolved**: The step 6 behavior may indicate a boundary rule or a different neighbor pattern (e.g., diagonal or row-specific). This remains unconfirmed.

---

## Summary  
- **g1**: Toggle cell on 0 (inconsistent step 5).  
- **g2**: Toggle cell on any state via [reuse skill: toggle-cell-value].  
- **g3**: Toggle cell via [reuse skill: toggle-cell-value], then apply neighbor rules based on cell state.  

**Unresolved Cases**:  
- g1’s behavior in step 5.  
- g3’s rule for clicking 1 (step 6).  

**Trajectory Evidence**:  
- g1: H03 steps 1, 3.  
- g2: H03 steps 2, 7.  
- g3: H03 steps 4, 6.
