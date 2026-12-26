---
name: state-prediction-p02-h12
description: |
  Skill for Instance P02
---

# Skill for Instance P02

## Glyph g1
**Observations**:  
- Clicking **F** (g1, value 1) toggles itself and the cell directly below (I).  
  - Before: F=1, I=1 → After: F=0, I=0 (Trajectory H12, Step 1).  

**Rule**:  
When a **g1** cell is clicked and its original value is **1**, toggle **itself** and the cell **directly below** (if within bounds).  

**Application**:  
[reuse skill: glyph-state-conditional-toggle | when: glyph-specific neighbor effects needed | provides: conditional neighbor toggles based on original value]  

**Unresolved Cases**:  
- No evidence for clicking **g1** cells with value **0**.

---

## Glyph g2
**Observations**:  
- Clicking **E** (g2, value 1) toggles itself.  
- Clicking **C** (g2, value 1) toggles itself.  
- Clicking **D** (g2, value 0) toggles itself.  
  - All steps (H12, Steps 2–5) show the clicked cell toggles regardless of its original value.  

**Rule**:  
When a **g2** cell is clicked, toggle **itself**, regardless of its original value (0 or 1).  

**Application**:  
[reuse skill: glyph-state-conditional-toggle | when: glyph-specific neighbor effects needed | provides: conditional neighbor toggles based on original value]  

**Unresolved Cases**:  
- None; all observed cases are consistent with the rule.

---

## Glyph g3
**Observations**:  
- Clicking **B** (g3, value 0) toggles itself.  
  - Before: B=0 → After: B=1 (Trajectory H12, Step 4).  

**Rule**:  
When a **g3** cell is clicked and its original value is **0**, toggle **itself**.  

**Application**:  
[reuse skill: glyph-state-conditional-toggle | when: glyph-specific neighbor effects needed | provides: conditional neighbor toggles based on original value]  

**Unresolved Cases**:  
- No evidence for clicking **g3** cells with value **1**. The effect for this case is **untested**.  

---

## Summary of Rules
- **g1**: Toggle self and cell below (if exists) when clicked as **1**.  
- **g2**: Always toggle self.  
- **g3**: Toggle self when clicked as **0** (behavior for **1** unknown).  

**Note**: Rules apply to all boards and goals, per the task constraints. Unresolved cases (e.g., g1/0, g3/1) require further observation.
