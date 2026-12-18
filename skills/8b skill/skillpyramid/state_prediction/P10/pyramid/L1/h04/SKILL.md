---
name: state-prediction-p10-h04
description: |
  Skill for Puzzle Instance P10 with reused toggle operation
---

# Skill for Puzzle Instance P10

## Glyph Transition Rules

### g1 (Buttons B, H)
**Rule**: Clicking a g1 cell flips itself.  
**Evidence**:  
- **Step 3**: Clicking D (g1, 0) → D flipped to 1.  
- **Step 4**: Clicking B (g1, 0) → B flipped to 1.  
- **Step 5**: Clicking C (g3, 0) → C flipped to 1 (g3 rule, not g1).  
**Untested Possibility**: If g1 is clicked when it is 1, the rule may involve neighbors (e.g., down or left), but no data exists to confirm this.  

**Application Procedure**:  
- When clicking a g1 cell, [reuse skill: toggle-clicked-cell | when: g1 click | provides: cell toggle]  
- No neighbors are affected.  

---

### g2 (Buttons D, F, G)
**Rule**: Clicking a g2 cell flips itself and the right neighbor.  
**Evidence**:  
- **Step 2**: Clicking G (g2, 0) → G flipped to 1, and right neighbor H (1) flipped to 0.  
- **Step 3**: Clicking D (g2, 0) → D flipped to 1, but no neighbor changes (contradicts rule). Wait, this suggests an inconsistency.  
**Correction**: Re-examining **Step 3**, the before state was "000000011" (G=0, H=1). After clicking D (g2, 0), the state became "000100101". This implies only D changed, contradicting the expected rule.  
**Revised Analysis**:  
- **Step 2** clearly shows g2 affecting the right neighbor.  
**Untested Possibility**: The rule for g2 may depend on the clicked cell's value. For example, clicking a g2 cell with value 0 flips itself and the right neighbor, while clicking a g2 cell with value 1 flips itself and the left neighbor.  

**Application Procedure**:  
- When clicking a g2 cell, [reuse skill: toggle-clicked-cell | when: g2 click | provides: cell toggle], then flip the right neighbor (if value is 0).  
- If value is 1, flip the left neighbor (unconfirmed).  

---

### g3 (Buttons A, C, I)
**Rule**: Clicking a g3 cell flips itself.  
**Evidence**:  
- **Step 1**: Clicking A (g3, 1) → A flipped to 0.  
- **Step 5**: Clicking C (g3, 0) → C flipped to 1.  
**Untested Possibility**: If g3 is clicked when it is 1, it may also affect neighbors (e.g., left or down), but no data exists to confirm this.  

**Application Procedure**:  
- When clicking a g3 cell, [reuse skill: toggle-clicked-cell | when: g3 click | provides: cell toggle].  
- No neighbors are affected.  

---

## Application to New Boards
To predict the board after a click on a new board:  
1. Identify the glyph of the clicked cell.  
2. Apply the rule for that glyph:  
   - **g1**: [reuse skill: toggle-clicked-cell | when: g1 click | provides: cell toggle]  
   - **g2**: [reuse skill: toggle-clicked-cell | when: g2 click | provides: cell toggle] and handle neighbor effects based on value  
   - **g3**: [reuse skill: toggle-clicked-cell | when: g3 click | provides: cell toggle]  
3. Ensure changes are applied simultaneously using the original board state.  

**Unresolved Cases**:  
- The rule for g2 when the clicked cell is 1 remains untested.  
- Potential neighbor effects for g1 and g3 when clicked as 1 are not confirmed.
