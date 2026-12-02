---
name: state-prediction-p02-h17
description: |
  Skill for Instance P02
---

# Skill for Instance P02

## Glyph g2 Transition Rule
**Observation**: Clicking a g2 cell toggles its value (0→1 or 1→0).  
**Supporting Evidence**:  
- **Trajectory H17, Step 1**: Clicking E (g2, value=1) → E becomes 0.  
- **Trajectory H17, Step 2**: Clicking D (g2, value=0) → D becomes 1.  
- **Trajectory H17, Step 3**: Clicking E (g2, value=0) → E becomes 1.  
- **Trajectory H17, Step 4**: Clicking C (g2, value=1) → C becomes 0.  
- **Trajectory H17, Step 5**: Clicking D (g2, value=1) → D becomes 0.  

**Application**: [reuse skill: glyph-state-conditional-toggle | when: handling g2 transitions]

---

## Glyph g1 Transition Rule  
**Observation**: Clicking a g1 cell toggles its value (0→1).  
**Supporting Evidence**:  
- **Trajectory H17, Step 6**: Clicking F (g1, value=0) → F becomes 1.  

**Unresolved Cases**:  
- No observations of clicking a g1 cell with value=1. Cannot confirm if the rule applies to 1→0 toggles.  

**Application**: [reuse skill: glyph-state-conditional-toggle | when: handling g1 transitions]

---

## Glyph g3 Transition Rule  
**Observation**: No clicks on g3 cells in the provided trajectory.  
**Supporting Evidence**: None.  

**Unresolved Cases**:  
- No data to infer rules for g3.  

**Application**: [reuse skill: glyph-state-conditional-toggle | when: handling g3 transitions]

---

## Summary  
- **g2**: Confirmed toggle rule (no neighbor effects).  
- **g1**: Tentative toggle rule (1 example) with conditional below neighbor effect.  
- **g3**: No observed behavior, but conditional right neighbor effect assumed per shared rules.  

**Note**: Rules apply to the original board state. Changes are applied simultaneously, clipped at boundaries, and do not trigger chained clicks.
