---
name: state-prediction-p04-h07
description: |
  Skill Output
---

### Skill Output

**Supported Rules:**

For each glyph (g1, g2, g3), clicking a cell with that glyph **flips the cell's state** (0 becomes 1, 1 becomes 0). No neighbors are affected by the click. This rule applies regardless of the cell's original state (0 or 1) or the surrounding board configuration. 

**Evidence:**
- **g1**: Clicking D (0 → 1), then D (1 → 0), I (0 → 1). No neighbors changed in any step.
- **g2**: Clicking H (1 → 0), F (0 → 1), H (1 → 0). No neighbors changed in any step.
- **g3**: Clicking A (0 → 1), E (0 → 1). No neighbors changed in any step.

**Application Procedure:**
1. Identify the glyph of the clicked cell.
2. Flip its state (0 → 1 or 1 → 0).
3. Leave all other cells unchanged, including neighbors.

**Unresolved Cases:**
- The problem states that "same glyph can affect neighbors differently based on the cell's state," but no such behavior is observed in the given trajectory. This suggests that the rules may be simpler than described, or that the trajectory does not cover all possible scenarios. Further data would be needed to confirm or refute this. 

**Citation:**
- Trajectory ID: H07. All steps in the trajectory confirm that clicking a cell with any glyph flips it, with no changes to neighbors.
