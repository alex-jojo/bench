---
name: state-prediction-p06-h20
description: |
  Skill for Instance P06
---

# Skill for Instance P06

## Glyph g1
**Rule**:  
- **When clicked cell is 1**: Flip the clicked cell. Flip the **right** and **down** neighbors (if within bounds). For neighbors:  
  - If neighbor was `1` → `0`  
  - If neighbor was `0` → `1`  
- **When clicked cell is 0**: Flip the clicked cell. Flip the **right** neighbor (if within bounds). For neighbors:  
  - If neighbor was `0` → `1`  

**Supporting Evidence**:  
- **Step 1**: Clicked E (g1, value 1). E flipped from `1→0`, F (right) from `1→0`, H (down) from `0→1`.  
- **Step 5**: Clicked G (g1, value 0). G flipped from `0→1`, H (right) from `0→1`.  

**Application**:  
To apply this rule, check the clicked cell's value. For value `1`, flip the cell and its right/down neighbors. For value `0`, flip the cell and its right neighbor. Clip changes at board boundaries.

---

## Glyph g2  
**Rule**:  
- **Always flip the clicked cell**. No neighbors are affected.  

**Supporting Evidence**:  
- **Step 4**: Clicked A (g2, value 1). A flipped from `1→0`.  
- **Step 6**: Clicked A (g2, value 0). A flipped from `0→1`.  

**Application**:  
Regardless of the clicked cell's value, flip it. No changes to neighbors.

---

## Glyph g3  
**Rule**:  
- **When clicked cell is 1**: Flip the clicked cell. No neighbors are affected.  
- **When clicked cell is 0**: **Unresolved**. No observations in this trajectory.  

**Supporting Evidence**:  
- **Step 2**: Clicked D (g3, value 1). D flipped from `1→0`. No neighbor changes.  

**Application**:  
For value `1`, flip the clicked cell. For value `0`, the behavior is unknown. This case requires further testing.

---

**Unresolved Cases**:  
- **g3 with value 0**: No evidence in this trajectory.  
- **g1 with value 0 and non-right/down neighbors**: Only right neighbor was tested.
