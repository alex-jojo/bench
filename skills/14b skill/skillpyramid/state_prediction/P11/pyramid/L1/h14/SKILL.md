---
name: state-prediction-p11-h14
description: |
  State-Transition Rules for Glyphs g1, g2, and g3
---

# State-Transition Rules for Glyphs g1, g2, and g3

## **g1**
**Rule**: Clicking a `g1` cell triggers [reuse skill: cell-toggle-self | when: cell is clicked | provides: self-value toggle]. No neighboring cells are affected.  
**Evidence**:  
- **Trajectory H14, Step 1**: Clicking `G` (g1, value 0) flipped it to 1. No other changes.  
- **No data for g1 clicked on 1** (untested).  

**Application**:  
- Click any `g1` cell. The self-toggle is handled by the `cell-toggle-self` skill. Neighbors remain unchanged.  

---

## **g2**  
**Rule**: Clicking a `g2` cell triggers [reuse skill: cell-toggle-self | when: cell is clicked | provides: self-value toggle]. If the clicked cell was 0:  
  - The right neighbor (if also 0) is flipped to 1.  
**Evidence**:  
- **Trajectory H14, Step 4**: Clicking `D` (g2, value 0) triggered self-toggle and flipped right neighbor `E` (value 0) to 1.  
- **Trajectory H14, Step 5**: Clicking `E` (g2, value 0) triggered self-toggle. Right neighbor `F` (value 1) remained unchanged.  

**Application**:  
- Click a `g2` cell. The self-toggle is handled by the `cell-toggle-self` skill. If the clicked cell was 0, check the right neighbor:  
  - If it was 0, flip it to 1.  
- If the clicked cell was 1 (untested), unknown effect.  

---

## **g3**  
**Rule**: Clicking a `g3` cell triggers [reuse skill: cell-toggle-self | when: cell is clicked | provides: self-value toggle]. No neighboring cells are affected.  
**Evidence**:  
- **Trajectory H14, Step 2**: Clicking `H` (g3, value 0) flipped it to 1. No other changes.  
- **Trajectory H14, Step 3**: Clicking `H` (g3, value 1) flipped it to 0. No other changes.  

**Application**:  
- Click any `g3` cell. The self-toggle is handled by the `cell-toggle-self` skill. Neighbors remain unchanged.  

---

## **Unresolved Cases**  
- **g1 and g2 when clicked on 1**: No observations in the trajectory. Rules for these scenarios are untested.  
- **g2 interactions with non-right neighbors**: The rule only specifies the right neighbor; other neighbors (e.g., above, below) are not addressed in the data.  

**Note**: The rules apply to any board configuration and are independent of the goal or remaining clicks.
