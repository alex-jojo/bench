---
name: state-prediction-p04-h05
description: |
  Skill for Instance P04
---

### Skill for Instance P04

#### Glyph g1 (Buttons D, G, I)
**Evidence**:  
- Clicking D (g1) when it was `0` (before: `101010111`) toggled it to `1` (after: `101110111`).  
- No other g1 clicks observed in the trajectory.  

**Rule**:  
When a g1 cell is clicked, it toggles its own state (0 → 1 or 1 → 0). This is supported by the observed transition for D. No evidence contradicts this rule, but further testing is needed to confirm behavior when a g1 cell is `1` and clicked.

---

#### Glyph g2 (Buttons B, F, H)
**Evidence**:  
- Clicking B (g2) when it was `1` (before: `110011111`) toggled it to `0` (after: `101011111`).  
- Clicking F (g2) when it was `0` (before: `110010111`) toggled it to `1` (after: `110011111`).  
- Clicking F (g2) when it was `1` (before: `101011111`) toggled it to `0` (after: `101010111`).  

**Rule**:  
When a g2 cell is clicked, it toggles its own state (0 → 1 or 1 → 0). All observed transitions align with this rule. No neighboring cells were affected in any step, and no evidence contradicts this behavior.

---

#### Glyph g3 (Buttons A, C, E)
**Evidence**:  
- Clicking C (g3) when it was `1` (before: `101111111`) toggled it to `0` (after: `110111111`).  
- No other g3 clicks observed in the trajectory.  

**Rule**:  
When a g3 cell is clicked, it toggles its own state (0 → 1 or 1 → 0). This is supported by the observed transition for C. However, no evidence confirms behavior when a g3 cell is `0` and clicked. Alternative explanations (e.g., toggling only if the cell is `1`) cannot be ruled out with the current data.

---

#### Application Procedure  
For any board with glyphs g1, g2, or g3:  
1. Identify the clicked button’s glyph and its current state (0 or 1).  
2. Toggle the clicked cell’s state (0 → 1 or 1 → 0).  
3. Apply changes simultaneously using the original board state.  
4. Leave neighboring cells unchanged unless further evidence suggests otherwise.  

**Uncertainty**:  
- g3’s behavior when clicked on a `0` is untested.  
- No evidence of neighbor effects for any glyph in this trajectory.
