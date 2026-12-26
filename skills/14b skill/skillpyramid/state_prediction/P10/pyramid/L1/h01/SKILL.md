---
name: state-prediction-p10-h01
description: |
  Skill for Instance P10 with atomic toggle reuse
---

# Skill for Instance P10

## Glyph g1
**Observations**: No clicks on g1 buttons (B, D, H) in the provided trajectory.  
**Evidence**: No data available to infer transition rules for g1 in this instance.  
**Application**:  
- [reuse skill: toggle-clicked-cell-value | when: clicking g1 cell | provides: toggle cell's value]  
- This rule is inferred from the shared atomic capability but has no observational evidence in this dataset. Further testing required.

---

## Glyph g2
**Observations**:  
- Clicking **E** (g2) when it was **1** → toggled to **0** (only E changed).  
- Clicking **F** (g2) when it was **1** → toggled to **0** (only F changed).  

**Evidence**:  
- Clicking g2 toggles the clicked cell's value (0 ↔ 1).  
- No neighbor changes observed in all cases.  

**Application**:  
- [reuse skill: toggle-clicked-cell-value | when: clicking g2 cell | provides: toggle cell's value]  
- Rule applies regardless of the clicked cell's original state (0 or 1).

---

## Glyph g3
**Observations**:  
- Clicking **I** (g3) when it was **1** → toggled to **0** (only I changed).  
- Clicking **I** (g3) when it was **0** → toggled to **1** (only I changed).  
- Clicking **I** (g3) when it was **1** again → toggled to **0** (only I changed).  

**Evidence**:  
- Clicking g3 toggles the clicked cell's value (0 ↔ 1).  
- No neighbor changes observed in all cases.  

**Application**:  
- [reuse skill: toggle-clicked-cell-value | when: clicking g3 cell | provides: toggle cell's value]  
- Rule applies regardless of the clicked cell's original state (0 or 1).

---

### Notes on Unresolved Cases
- **g1** rules are **untested** in this trajectory.  
- **g2** and **g3** rules are now explicitly delegated to the `toggle-clicked-cell-value` atomic skill.  
- No evidence of neighbor effects for any glyph in this data.  
- Terminal reward (0) indicates the attempt did not match the goal, but individual steps may still follow inferred rules.
