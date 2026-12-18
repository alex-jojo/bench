---
name: state-prediction-p01-h04
description: |
  Skill for Instance P01 with reusable toggle operation
---

# Skill for Instance P01

## Glyph Transition Rules

### g1 (Buttons H, I)
**Rule**: Clicking a g1 cell flips its value. No neighbors are affected.  
**Evidence**:  
- Clicking **H** (initial value 1) flipped it to 0 (trajectory step 3).  
- Clicking **I** (initial value 0) flipped it to 1 (trajectory step 2).  
**Application**:  
- When a g1 cell is clicked:  
  [reuse skill: toggle-clicked-cell | when: g1 cell clicked | provides: base toggle operation]  
  - No neighbors are affected.  

---

### g2 (Button G)
**Rule**: Clicking a g2 cell flips its value. If the original value was **1**, the **right neighbor** flips.  
**Evidence**:  
- Clicking **G** (initial value 1) flipped it to 0 and caused its right neighbor **H** to flip from 0 to 1 (trajectory step 1).  
**Application**:  
- When a g2 cell is clicked:  
  [reuse skill: toggle-clicked-cell | when: g2 cell clicked | provides: base toggle operation]  
  - If the clicked cell was **1**, flip its **right neighbor**.  

---

### g3 (Buttons B, C, D)
**Rule**: Clicking a g3 cell flips its value. No neighbors are affected.  
**Evidence**:  
- Clicking **D** (initial value 0) flipped it to 1 (trajectory step 4).  
- Clicking **C** (initial value 0) flipped it to 1 (trajectory step 5).  
**Application**:  
- When a g3 cell is clicked:  
  [reuse skill: toggle-clicked-cell | when: g3 cell clicked | provides: base toggle operation]  
  - No neighbors are affected.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, or g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule**:  
   - For **g1/g3**:  
     [reuse skill: toggle-clicked-cell | when: g1/g3 cell clicked | provides: base toggle operation]  
     - No neighbors are affected.  
   - For **g2**:  
     [reuse skill: toggle-clicked-cell | when: g2 cell clicked | provides: base toggle operation]  
     - If the clicked cell was **1**, flip its **right neighbor**.  
4. **Update the board** using the original state (no chained changes).  

**Note**: Rules apply simultaneously across all cells. Unresolved cases (e.g., g2 when clicked on 0) require further testing.
