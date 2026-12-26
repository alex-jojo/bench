---
name: state-prediction-p07-h03
description: |
  Skill for Instance P07
---

# Skill for Instance P07

## Glyph g1
**Evidence**:  
- Clicking **G** (g1, value 0) flipped it to 1 (step 2).  
- Clicking **I** (g1, value 1) flipped it to 0 (step 3).  

**Rule**:  
Clicking a **g1** cell **flips its value** (0→1 or 1→0), regardless of its original state. No neighbors are affected.  

**Application**:  
When a **g1** button is clicked, the cell itself toggles its value. Neighboring cells remain unchanged.

---

## Glyph g2
**Evidence**:  
- Clicking **F** (g2, value 1) flipped it to 0 (step 1).  
- Clicking **A** (g2, value 1) flipped it to 0 (step 4).  

**Rule**:  
Clicking a **g2** cell **flips its value** (0→1 or 1→0), regardless of its original state. No neighbors are affected.  

**Application**:  
When a **g2** button is clicked, the cell itself toggles its value. Neighboring cells remain unchanged.

---

## Glyph g3
**Evidence**:  
No recorded clicks on **g3** buttons (B, D, E) in the trajectory. All g3 buttons in the initial state had value 0.  

**Rule**:  
**Unknown**. No observations in the trajectory provide data to infer the transition rule for **g3**.  

**Application**:  
Cannot be determined from the given data. Further experimentation with **g3** buttons is required to identify their behavior.

---

### Summary  
- **g1** and **g2** toggle their own value on click, with no neighbor effects.  
- **g3** rules are **untested** in this trajectory.  
- **Terminal Reward**: The final state (001000110) did not match the goal (001110010), so the reward was 0.  

**Note**: The rules for **g1** and **g2** are consistent with observed transitions. **g3** requires additional data.
