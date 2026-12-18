---
name: state-prediction-p08-h11
description: |
  Applies toggle-cell-value to g1, g2, or g3 glyphs with glyph-specific triggers
---

### Skill Output

#### **Glyph g1**
- **Rule**: Clicking a `g1` cell toggles the clicked cell itself. No neighboring cells are affected.
- **Application**: When clicking a `g1` cell, [reuse skill: toggle-cell-value | when: glyph is g1 | provides: cell toggle] 

#### **Glyph g2**
- **Rule**: Clicking a `g2` cell toggles the clicked cell itself. No neighboring cells are affected.
- **Application**: When clicking a `g2` cell, [reuse skill: toggle-cell-value | when: glyph is g2 | provides: cell toggle] 

#### **Glyph g3**
- **Rule**: Clicking a `g3` cell toggles the clicked cell itself. No neighboring cells are affected.
- **Application**: When clicking a `g3` cell, [reuse skill: toggle-cell-value | when: glyph is g3 | provides: cell toggle] 

---

### **Unresolved Cases**
- **Boundary Effects**: The rules do not account for board boundaries (e.g., corner cells like I or G). However, the observed steps show no changes to neighbors, implying no boundary-specific behavior is required.
- **Neighbor Interaction**: The rules do not involve neighboring cells, which contradicts the problem's note about same glyphs affecting neighbors differently. This may indicate missing data or a simplified rule set in the given trajectory.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked button (e.g., `g1`, `g2`, or `g3`).
2. **[Reuse toggle-cell-value skill]** to flip the clicked cell's value (0 → 1 or 1 → 0).
3. **Leave all other cells unchanged**, including neighbors.

This skill applies to any board configuration, as the rules are consistent across the observed steps.
