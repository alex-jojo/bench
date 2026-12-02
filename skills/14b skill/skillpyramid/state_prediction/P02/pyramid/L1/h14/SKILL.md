---
name: state-prediction-p02-h14
description: |
  Skill for Instance P02 with glyph-specific state transitions
---

# Skill for Instance P02

## Glyph g1
**Rule**: Clicking a g1 cell toggles its value (0 → 1 or 1 → 0).  
**Evidence**:  
- Clicking H (g1, 0 → 1) in step 3 (before: `000000000`, after: `000000010`).  
- Clicking F (g1, 0 → 1) in step 4 (before: `000000010`, after: `000001010`).  
- Clicking A (g1, 0 → 1) in step 5 (before: `000001010`, after: `100001010`).  
**Application**:  
[reuse skill: glyph-state-conditional-toggle | when: g1 clicked | provides: conditional toggle with neighbor effects]  
**Unresolved**: Behavior when a g1 cell is 1 is untested.

---

## Glyph g2
**Rule**: Clicking a g2 cell when it is 0 turns all cells to 0.  
**Evidence**:  
- Clicking E (g2, 0) in step 2 (before: `000010000`, after: `000000000`).  
**Application**: If the clicked g2 cell is 0, set all cells to 0.  
**Unresolved**: Behavior when a g2 cell is 1 is untested.

---

## Glyph g3
**Rule**: Clicking a g3 cell when it is 1 turns it to 0.  
**Evidence**:  
- Clicking I (g3, 1 → 0) in step 1 (before: `000010001`, after: `000010000`).  
**Application**:  
[reuse skill: glyph-state-conditional-toggle | when: g3 clicked | provides: conditional toggle with neighbor effects]  
**Unresolved**: Behavior when a g3 cell is 0 is untested.

---

### Notes
- All changes are applied simultaneously using the original board state.  
- Rules are independent of the goal and remaining clicks.  
- Unobserved cases (e.g., g1/1, g2/1, g3/0) are not ruled out but remain untested.
