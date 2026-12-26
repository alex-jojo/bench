---
name: state-prediction-p10-h07
description: |
  Skill for Instance P10 with reused toggle operation
---

# Skill for Instance P10

## Glyph g1
**Evidence**:  
- Clicking B (g1, value 0) toggles itself from 0→1.  
- Clicking H (g1, value 1) toggles itself from 1→0.  

**Rule**:  
Clicking a **g1** cell toggles its value (0→1 or 1→0) **regardless of its initial state**. No neighboring cells are affected.  

**Application**:  
When a **g1** cell is clicked:  
[reuse skill: toggle-cell-value | when: cell clicked | provides: toggle self value]  

---

## Glyph g2
**Evidence**:  
- Clicking G (g2, value 1) toggles itself from 1→0.  
- Clicking E (g2, value 1) toggles itself from 1→0.  

**Rule**:  
Clicking a **g2** cell toggles its value (0→1 or 1→0) **regardless of its initial state**. No neighboring cells are affected.  

**Application**:  
When a **g2** cell is clicked:  
[reuse skill: toggle-cell-value | when: cell clicked | provides: toggle self value]  

---

## Glyph g3
**Evidence**:  
- Clicking C (g3, value 1) toggles itself and A (two positions to the left) from 1→0.  
- Clicking C (g3, value 0) toggles itself and A from 0→1.  
- Clicking A (g3, value 1) toggles itself from 1→0.  
- Clicking I (g3, value 1) toggles itself from 1→0.  

**Rule**:  
Clicking a **g3** cell toggles its value (0→1 or 1→0). **Additionally**, if the cell is in **column 3** (e.g., C or I), it toggles the cell **two positions to the left in the same row** (e.g., A for C, G for I). This effect **does not occur** for I in this trajectory (e.g., G remains unchanged in step H07-8), suggesting **inconsistent or untested behavior**.  

**Application**:  
When a **g3** cell is clicked:  
1. [reuse skill: toggle-cell-value | when: cell clicked | provides: toggle self value]  
2. If the cell is in **column 3**, toggle the cell **two positions to the left in the same row** (e.g., A for C, G for I).  

**Uncertainty**:  
The rule for **g3** is **partially supported** by steps H07-3 and H07-7 (C toggles A and itself), but **not confirmed** for I (H07-8). This may indicate a **position-dependent rule** or an **untested scenario**. Further data is needed to confirm if the "two-left" toggle applies universally to column 3 cells.  

--- 

**Summary**:  
- **g1** and **g2** now use the shared [toggle-cell-value] operation for self-toggle.  
- **g3** uses the shared operation for self-toggle, with an additional rule to toggle the cell two positions to the left in column 3 (behavior uncertain for I).
