---
name: state-prediction-p02-h18
description: |
  Skill Output
---

### Skill Output

#### **Rules for Glyphs g1, g2, g3**

**g1 (Glyph "g1")**  
- **When clicked cell is 1**:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - The cell **below** (if exists) **flips**.  
- **When clicked cell is 0**:  
  - No effect on the clicked cell or neighbors.  

**g2 (Glyph "g2")**  
- **When clicked cell is 0**:  
  - The clicked cell **flips**.  
  - No effect on neighbors.  
- **When clicked cell is 1**:  
  - No evidence in the trajectory to infer rules.  
  - Assumed to behave as per the above (flip on 0, no effect on 1).  

**g3 (Glyph "g3")**  
- **When clicked cell is 0**:  
  - The clicked cell **flips**.  
  - No effect on neighbors.  
- **When clicked cell is 1**:  
  - The clicked cell **flips**.  
  - The cell **to the right** (if exists) **flips**.  

---

#### **Supporting Evidence**

**g1**:  
- **Step 1**: Clicking F (g1, value 1) → F flips to 0, I (below) flips to 1.  
- **Inference**: g1 flips the clicked cell and the cell below when the clicked cell is 1.  

**g2**:  
- **Step 6**: Clicking E (g2, value 0) → E flips to 1. No neighbors change.  
- **Step 7**: Clicking C (g2, value 0) → C flips to 1. No neighbors change.  
- **Inference**: g2 flips the clicked cell when it is 0.  

**g3**:  
- **Step 2**: Clicking B (g3, value 0) → B flips to 1. No neighbors change.  
- **Step 3**: Clicking I (g3, value 1) → I flips to 0. No neighbors change.  
- **Step 5**: Clicking G (g3, value 1) → G flips to 0, H (right) flips to 0.  
- **Inference**: g3 flips the clicked cell and the cell to the right when the clicked cell is 1.  

---

#### **Application Procedure**

1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's value** (0 or 1) before the click.  
3. **Apply the rule for the glyph**:  
   - **g1**: If the clicked cell is 1, flip it and the cell below.  
   - **g2**: If the clicked cell is 0, flip it.  
   - **g3**: If the clicked cell is 0, flip it. If the clicked cell is 1, flip it and the cell to the right (if exists).  
4. **Apply changes simultaneously** using the original board state.  
5. **Clip at boundaries** and ignore cells outside the board.  

---

#### **Unresolved Cases**  
- **g2** when the clicked cell is 1: No evidence in the trajectory.  
- **g3** when the clicked cell is 1 and the right neighbor is 0: Step 4 shows no flip, but the rule suggests a flip. This discrepancy may require further observations.  

#### **Terminal Reward**  
- A recorded attempt earns **1** if the final state matches the goal ("000010000"), otherwise **0**.  

This skill is derived from the observed transitions in the trajectory and applies to the given instance.
