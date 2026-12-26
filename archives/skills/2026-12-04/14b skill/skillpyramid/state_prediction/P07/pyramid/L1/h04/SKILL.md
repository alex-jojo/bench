---
name: state-prediction-p07-h04
description: |
  Provisional Skill for Instance P07
---

# Provisional Skill for Instance P07

## Glyph g1
**Evidence**: 
- Clicking **C** (g1) when it was `1` (initial state) changed it to `0` (step 2). 
- Clicking **C** (g1) when it was `0` (step 6) changed it to `1`. 
- Clicking **G** (g1) when it was `1` (initial state) changed it to `0` in step 5, but this step was not explicitly observed (no trajectory data for G being clicked). 

**Rule**: 
- [reuse skill: cell-self-toggle | when: g1 cell clicked | provides: toggle cell value 0↔1]

**Unresolved**: No evidence of neighbor effects for `g1` (only self-toggle confirmed).

---

## Glyph g2
**Evidence**: 
- Clicking **H** (g2) when it was `1` (initial state) changed it to `0` (step 4). 

**Rule**: 
- [reuse skill: cell-self-toggle | when: g2 cell clicked | provides: toggle cell value 0↔1]

**Unresolved**: Only one observation (clicking `1`→`0`). No evidence for clicking `0`→`1` or neighbor effects.

---

## Glyph g3
**Evidence**: 
- Clicking **B** (g3) when it was `1` (initial state) changed it to `0` (step 1). 
- Clicking **D** (g3) when it was `0` (initial state) changed it to `1` (step 3). 

**Rule**: 
- [reuse skill: cell-self-toggle | when: g3 cell clicked | provides: toggle cell value 0↔1]

**Unresolved**: No evidence of neighbor effects for `g3` (only self-toggle confirmed).

---

## General Notes
- **All observed transitions** are handled by the [reuse skill: cell-self-toggle | when: any cell clicked | provides: toggle cell value 0↔1] operation. 
- **No evidence** of state-dependent neighbor effects in the given trajectory. 
- **Assumption**: The cell-self-toggle rule applies uniformly across all glyphs and positions. 
- **Limitation**: Rules are inferred from limited observations; neighbor effects remain untested. 

**Application Procedure**: 
1. Identify the glyph of the clicked cell. 
2. [reuse skill: cell-self-toggle | when: cell clicked | provides: toggle cell value 0↔1]
3. Confirm only the clicked cell's value has changed.
