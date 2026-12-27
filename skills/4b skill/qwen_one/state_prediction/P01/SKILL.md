

### Skill Output

**Skill: State-Transition Rules for Glyphs g1, g2, and g3**

**Glyph g1:**
- **Rule:** Clicking a cell with glyph `g1` toggles its state (0 ↔ 1). No neighbors are affected.
- **Supporting Evidence:**
  - In trajectory **H01**, clicking `H` (g1) changes it from 0 → 1. No neighbors (G, E, I) change.
  - In trajectory **H07**, clicking `I` (g1) changes it from 0 → 1. No neighbors (H, J) change.
  - In trajectory **H02**, clicking `H` (g1) changes it from 1 → 0. No neighbors (G, I) change.
- **Application Procedure:** Clicking any `g1` cell toggles its state independently of neighbors.

**Glyph g2:**
- **Rule:** Clicking a cell with glyph `g2` toggles its state (0 ↔ 1). No neighbors are affected.
- **Supporting Evidence:**
  - In trajectory **H01**, clicking `G` (g2) changes it from 0 → 1. No neighbors (F, H) change.
  - In trajectory **H07**, clicking `G` (g2) changes it from 1 → 0. No neighbors (F, H) change.
  - In trajectory **H02**, clicking `F` (g2) changes it from 0 → 1. No neighbors (E, G) change.
- **Application Procedure:** Clicking any `g2` cell toggles its state independently of neighbors.

**Glyph g3:**
- **Rule:** Clicking a cell with glyph `g3` toggles its state (0 ↔ 1). No neighbors are affected.
- **Supporting Evidence:**
  - In trajectory **H01**, clicking `B` (g3) changes it from 1 → 0. No neighbors (A, C) change.
  - In trajectory **H07**, clicking `C` (g3) changes it from 1 → 0. No neighbors (B, D) change.
  - In trajectory **H02**, clicking `D` (g3) changes it from 1 → 0. No neighbors (C, E) change.
- **Application Procedure:** Clicking any `g3` cell toggles its state independently of neighbors.

**Unresolved Cases:**
- No evidence suggests that any glyph affects neighbors. All observed transitions involve only the clicked cell being toggled. The neighbor_table and stencil are not utilized in the provided trajectories, implying that the rules are strictly cell-specific toggles.

**Terminal Reward:**
- A terminal reward of 1 is achieved only when the final board state matches the goal state. The rules for toggling cells are consistent across all trajectories, and the success of a trajectory depends solely on the sequence of clicks aligning with the goal.