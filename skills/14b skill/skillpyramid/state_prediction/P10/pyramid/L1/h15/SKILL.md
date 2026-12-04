---
name: state-prediction-p10-h15
description: |
  Skill for Instance P10 with shared toggle operation
---

# Skill for Instance P10

## Glyph g1
**Rule:** Clicking a `g1` cell triggers [reuse skill: toggle-cell-value | when: cell clicked | provides: self-value toggle]. No neighboring cells are affected.  
**Evidence:**  
- **Step 1:** Clicking `B` (g1, value=1) changed it to 0. No other cells changed.  
- **Step 6:** Clicking `H` (g1, value=0) changed it to 1. No other cells changed.  
**Application:** When a `g1` cell is clicked, the shared toggle operation flips its value (0 ↔ 1). This applies regardless of its initial state (0 or 1).  

---

## Glyph g2
**Rule:**  
- If the clicked `g2` cell is **1**, [reuse skill: toggle-cell-value | when: cell clicked | provides: self-value toggle] is triggered (turning it to 0), and the **cell to the right** (if within bounds) toggles to **1**.  
- If the clicked `g2` cell is **0**, [reuse skill: toggle-cell-value | when: cell clicked | provides: self-value toggle] is triggered (turning it to 1), and no other cells change.  
**Evidence:**  
- **Step 4:** Clicking `E` (g2, value=1) changed `E` to 0 and `F` (right neighbor) to 1.  
- **Step 5:** Clicking `G` (g2, value=0) changed `G` to 1. No other cells changed.  
**Application:**  
- For a `g2` cell with value **1**, the shared toggle operation is used to flip it to 0, and the right neighbor is manually toggled.  
- For a `g2` cell with value **0**, the shared toggle operation is used to flip it to 1.  

---

## Glyph g3
**Rule:** Clicking a `g3` cell with value **1** triggers [reuse skill: toggle-cell-value | when: cell clicked | provides: self-value toggle], turning it to 0. The effect of clicking a `g3` cell with value 0 is **unobserved**.  
**Evidence:**  
- **Step 3:** Clicking `I` (g3, value=1) changed it to 0. No other cells changed.  
**Application:**  
- Clicking a `g3` cell with value **1** uses the shared toggle operation to turn it to 0.  
- **Unresolved:** No evidence exists for clicking a `g3` cell with value 0. The rule for this case remains unknown.  

---

### Notes on Boundary Conditions
- For `g2` cells on the rightmost column (e.g., `I`), clicking them when value=1 would trigger the shared toggle operation (self to 0) but **not** affect a nonexistent right neighbor.  
- All changes occur simultaneously based on the **original board state** before the click.  
- This skill applies to all boards with the same glyph definitions, assuming consistent rules across instances.
