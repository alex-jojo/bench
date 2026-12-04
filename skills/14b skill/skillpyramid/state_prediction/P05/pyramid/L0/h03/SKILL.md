---
name: state-prediction-p05-h03
description: |
  Provisional Skill for Instance P05
---

# Provisional Skill for Instance P05

## Glyph g2 Transition Rule
**Observations**:  
- Clicking **g2** (buttons A, C, G) toggles the cell itself regardless of its initial value (0 or 1).  
  - Example 1: Clicking A (value 1) in step 1 of trajectory H03 changed A from 1 → 0.  
  - Example 2: Clicking C (value 0) in step 3 of H03 changed C from 0 → 1.  
- **No neighboring cells** are affected by clicking g2.  

**Application**:  
When a g2 cell is clicked, toggle its value (0 ↔ 1) **only**. This rule applies at all board boundaries (e.g., clicking a corner g2 cell only toggles itself).

---

## Glyph g3 Transition Rule  
**Observations**:  
- Clicking **g3** (buttons D, E, I) toggles the cell itself **and the cell to its right** (if within bounds).  
  - Example 1: Clicking D (value 0) in step 2 of H03 toggled D (0 → 1) and E (0 → 1).  
  - Example 2: Clicking E (value 1) in step 4 of H03 toggled E (1 → 0) and F (0 → 1).  
  - Example 3: Clicking I (value 1) in step 5 of H03 toggled I (1 → 0) (no cell to the right exists).  

**Application**:  
When a g3 cell is clicked, toggle its value (0 ↔ 1) and the cell **immediately to its right** (if that cell exists). This applies even if the clicked cell was 0 or 1.

---

## Glyph g1 Transition Rule  
**Observations**:  
- No recorded attempts in trajectory H03 clicked any g1 cells (buttons B, F, H).  
- **No evidence** to infer g1's transition rule.  

**Application**:  
The behavior of g1 is **untested** in this trajectory. Additional observations are required to determine its rules.

---

## Summary  
- **g2**: Toggle self only.  
- **g3**: Toggle self and cell to the right.  
- **g1**: Rules unknown (no data in this trajectory).  

**Unresolved Cases**:  
- g1's behavior remains undetermined.  
- The rules apply **independently** of the goal and remaining clicks.  
- All changes are applied **simultaneously** using the original board state.
