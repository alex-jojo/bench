---
name: state-prediction-p06-h03
description: |
  Skill for Instance P06: State-Transition Rules for Glyphs g1, g2, g3
---

# Skill for Instance P06: State-Transition Rules for Glyphs g1, g2, g3

## **Glyph g1**
**Rule**:  
- **If the clicked cell is 0**: Flip the clicked cell and its right neighbor.  
- **If the clicked cell is 1**: Flip the clicked cell, its right neighbor, and its down neighbor.  

**Supporting Evidence**:  
- **Step 2 (click E, g1, value=1)**:  
  - Original: E=1, F=1, H=0.  
  - After: E=0, F=0, H=1.  
  - Confirms flipping of self (E), right (F), and down (H).  
- **Step 3 (click G, g1, value=0)**:  
  - Original: G=0, H=0.  
  - After: G=1, H=1.  
  - Confirms flipping of self (G) and right (H).  

**Application**:  
When clicking a g1 button:  
1. Check the clicked cell's value (0 or 1).  
2. Flip the clicked cell.  
3. If value=0: Flip the right neighbor.  
4. If value=1: Flip the right and down neighbors.  
5. Apply changes simultaneously using original values.  

---

## **Glyph g2**  
**Rule**:  
- **If the clicked cell is 0**: Flip the clicked cell and its up neighbor.  

**Supporting Evidence**:  
- **Step 4 (click H, g2, value=0)**:  
  - Original: H=0, E=0.  
  - After: H=1, E=1.  
  - Confirms flipping of self (H) and up neighbor (E).  

**Application**:  
When clicking a g2 button:  
1. Check the clicked cell's value (0 or 1).  
2. If value=0: Flip the clicked cell and its up neighbor.  
3. If value=1: No evidence in this trajectory; behavior is **untested**.  

---

## **Glyph g3**  
**Rule**:  
- **Always flip the clicked cell**, regardless of its original value (0 or 1).  

**Supporting Evidence**:  
- **Step 1 (click B, g3, value=1)**:  
  - Original: B=1.  
  - After: B=0.  
- **Step 5 (click F, g3, value=0)**:  
  - Original: F=0.  
  - After: F=1.  

**Application**:  
When clicking a g3 button:  
1. Flip the clicked cell (0→1 or 1→0).  
2. No neighbors are affected.  

---

## **Unresolved Cases**  
- **g2 when clicked on 1**: No observations in this trajectory.  
- **g1 when clicked on 1 near board boundaries**: The rule assumes neighbors exist; behavior at edges (e.g., clicking a cell with no down neighbor) is **untested**.  

**Note**: Rules apply to all boards, but edge cases (e.g., boundary clipping) must be handled by clipping to the board.
