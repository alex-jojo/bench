

```markdown
# State-Transition Rules for Glyphs g1, g2, and g3

## Overview
Each glyph (g1, g2, g3) toggles the clicked cell's value (0 ↔ 1) when clicked. The rule applies independently of the cell's initial state (0 or 1), and neighboring cells are not modified. This behavior is consistent across all trajectories, where clicking a glyph changes only the clicked cell's value.

---

## Glyph g1
**Rule**: Clicking a g1 glyph toggles the clicked cell's value (0 → 1 or 1 → 0).  
**Evidence**:  
- Trajectory H01: Clicking A (g1) changes from 0 → 1.  
- Trajectory H02: Clicking F (g1) changes from 0 → 1.  
- Trajectory H04: Clicking A (g1) changes from 0 → 1.  
- Trajectory H06: Clicking A (g1) changes from 0 → 1.  
- Trajectory H09: Clicking A (g1) changes from 0 → 1.  
- Trajectory H18: Clicking A (g1) changes from 0 → 1.  

**Application**:  
- Clicking a g1 glyph toggles the clicked cell's value.  
- Neighboring cells remain unchanged.  

---

## Glyph g2
**Rule**: Clicking a g2 glyph toggles the clicked cell's value (0 → 1 or 1 → 0).  
**Evidence**:  
- Trajectory H01: Clicking E (g2) changes from 1 → 0.  
- Trajectory H02: Clicking D (g2) changes from 1 → 0.  
- Trajectory H04: Clicking E (g2) changes from 0 → 1.  
- Trajectory H07: Clicking C (g2) changes from 0 → 1.  
- Trajectory H12: Clicking C (g2) changes from 0 → 1.  

**Application**:  
- Clicking a g2 glyph toggles the clicked cell's value.  
- Neighboring cells remain unchanged.  

---

## Glyph g3
**Rule**: Clicking a g3 glyph toggles the clicked cell's value (0 → 1 or 1 → 0).  
**Evidence**:  
- Trajectory H01: Clicking I (g3) changes from 1 → 0.  
- Trajectory H02: Clicking G (g3) changes from 1 → 0.  
- Trajectory H04: Clicking G (g3) changes from 1 → 0.  
- Trajectory H06: Clicking H (g3) changes from 1 → 0.  
- Trajectory H08: Clicking G (g3) changes from 1 → 0.  
- Trajectory H12: Clicking G (g3) changes from 1 → 0.  

**Application**:  
- Clicking a g3 glyph toggles the clicked cell's value.  
- Neighboring cells remain unchanged.  

---

## Notes
- All glyphs (g1, g2, g3) apply the same rule: toggling the clicked cell's value.  
- No evidence in the trajectories suggests that clicking a 0 or 1 cell affects neighboring cells differently.  
- The rule applies independently of the board's goal or remaining clicks.  
- The terminal reward depends on whether the final board matches the goal, not on the transition rules themselves.  
```