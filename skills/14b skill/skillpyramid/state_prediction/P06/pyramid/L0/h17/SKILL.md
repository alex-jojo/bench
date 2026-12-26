---
name: state-prediction-p06-h17
description: |
  Skill for Instance P06
---

### Skill for Instance P06

#### **g1 Rules**
- **When clicked cell is 0**: Flip the clicked cell, its right neighbor, and its down neighbor (if within bounds).
  - **Evidence**: 
    - **Step 1 (click E)**: Clicked E (0) flipped E, F (right), and H (down).
    - **Step 7 (click G)**: Clicked G (0) flipped G and H (right; down is out of bounds, so no change).
- **When clicked cell is 1**: Flip only the clicked cell.
  - **Evidence**: 
    - **Step 6 (click I)**: Clicked I (1) flipped only I.

#### **g2 Rules**
- **When clicked cell is 0**: Flip the clicked cell, its left neighbor, and its up-right neighbor (if within bounds).
  - **Evidence**: 
    - **Step 2 (click H)**: Clicked H (0) flipped H, G (left), and F (up-right).
- **When clicked cell is 1**: Flip the clicked cell and its up-right neighbor (if within bounds).
  - **Evidence**: 
    - **Step 3 (click C)**: Clicked C (1) flipped C and B (left; up-right is out of bounds, so only left).
    - **Step 4 (click H)**: Clicked H (1) flipped H and F (up-right).

#### **g3 Rules**
- **When clicked cell is 1**: Flip only the clicked cell.
  - **Evidence**: 
    - **Step 5 (click D)**: Clicked D (1) flipped only D.
- **When clicked cell is 0**: **Unresolved**. No observations in the trajectory where g3 is clicked with value 0.

---

### Application Procedure
- **For g1**: Check the clicked cell's value. If 0, flip self, right, and down neighbors (within bounds). If 1, flip only self.
- **For g2**: Check the clicked cell's value. If 0, flip self, left, and up-right neighbors (within bounds). If 1, flip self and up-right neighbor (within bounds).
- **For g3**: Only observed behavior is flipping the clicked cell when it is 1. No evidence for 0; assume behavior is unknown unless further data is available.

---

### Notes
- **g3's 0 case** is not determined by the provided trajectory. The rule for g3 when clicked is 1 is supported by one example, but this does not confirm it as an "always" rule.
- All other rules are supported by multiple observations across different positions and board states.
