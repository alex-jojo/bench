---
name: state-prediction-p08-h11
description: |
  When to use state-prediction-p08-h11.
---

# Skill: Button Click Transition Rules

## Supported Rules
The following rules govern the behavior of glyphs **g1**, **g2**, and **g3** based on the observed trajectory:

### **g1**
- **Rule**: When clicked, the cell **flips** (0 → 1 or 1 → 0).  
- **Neighbor Effect**: No changes to neighboring cells.  
- **Evidence**:  
  - Clicking **I (g1)** when it was 0 → flipped to 1 (no neighbor changes).  
  - Clicking **H (g3)** when it was 0 → flipped to 1 (no neighbor changes).  

### **g2**
- **Rule**: When clicked, the cell **flips** (0 → 1 or 1 → 0).  
- **Neighbor Effect**: No changes to neighboring cells.  
- **Evidence**:  
  - Clicking **D (g2)** when it was 0 → flipped to 1 (neighbors C, E, G remained unchanged).  

### **g3**
- **Rule**: When clicked, the cell **flips** (0 → 1 or 1 → 0).  
- **Neighbor Effect**: No changes to neighboring cells.  
- **Evidence**:  
  - Clicking **A (g3)** when it was 1 → flipped to 0 (neighbor B remained unchanged).  
  - Clicking **F (g3)** when it was 0 → flipped to 1 (neighbors E and G remained unchanged).  

## Application Procedure
1. [reuse skill: cell-flip-atomic | when: glyph is g1, g2, or g3 | provides: flip operation]  
2. **Identify the clicked cell's glyph** (g1, g2, or g3).  
3. **Check the cell's original value** (0 or 1).  
4. **Flip the cell** (0 → 1 or 1 → 0).  

## Unresolved Cases
- The rules do not account for board boundaries or compound stencils (e.g., "down_right") as observed in the trajectory.  
- The problem states that the same glyph may have different effects based on the clicked cell's state, but the provided trajectory does not include such scenarios.  

## Cited Trajectory
- **Trajectory H11**: The successful sequence of clicks (I → A → F → D → H) confirms that all glyphs behave identically in terms of flipping the clicked cell and leaving neighbors unchanged.  
- **Terminal Reward**: Achieved by matching the goal state "001111110" after applying the rules.
