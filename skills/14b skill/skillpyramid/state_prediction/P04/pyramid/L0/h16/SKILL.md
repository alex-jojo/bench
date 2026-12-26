---
name: state-prediction-p04-h16
description: |
  Skill for Instance P04
---

# Skill for Instance P04

## Glyph g1
**Evidence**: 
- Clicking button **I** (g1, value 0) flips it to 1. No neighbors changed.
- Clicking button **G** (g1, value 0) flips it to 1. No neighbors changed.

**Rule**:  
When a **g1** cell is clicked and its original value is **0**, it flips to **1**. No neighboring cells are affected.  
**Uncertainty**: No evidence for behavior when a **g1** cell is clicked on **1** (no such clicks in the trajectory).

---

## Glyph g2
**Evidence**: 
- Clicking button **B** (g2, value 1) flips it to 0. No neighbors changed.
- Clicking button **F** (g2, value 0) flips it to 1. No neighbors changed.

**Rule**:  
When a **g2** cell is clicked, it flips its value (0→1 or 1→0). No neighboring cells are affected.  
**Uncertainty**: None—consistent behavior observed for both 0 and 1 states.

---

## Glyph g3
**Evidence**:  
No clicks occurred on any **g3** cells (A, C, E) in the trajectory.  

**Rule**:  
**Unknown**. No observations in this trajectory to determine the behavior of **g3**.  

---

## Application Procedure
- For **g1** and **g2**, clicking a cell flips its value (0↔1) **only** if the original value is **0** (for **g1**) or **any value** (for **g2**).  
- For **g3**, no rules can be applied based on this trajectory.  
- Changes occur **simultaneously** using the original board state.  
- **Goal**: Use these rules to predict board states for future tasks.  

**Trajectory Reference**: H16 (steps 1–4).
