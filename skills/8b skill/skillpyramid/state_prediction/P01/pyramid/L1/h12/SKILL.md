---
name: state-prediction-p01-h12
description: |
  Skill: Transition Rules for Glyphs g1, g2, and g3 with base toggle reuse
---

### Skill: Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: [reuse skill: toggle-clicked-cell | when: clicking g1 | provides: base toggle]  
- **Evidence**: Clicking button I (g1, initial value 0) in the final step changes it to 1. No other g1 clicks are observed, but this aligns with the base toggle behavior.

#### **Glyph g2**
- **Rule**: [reuse skill: toggle-clicked-cell | when: clicking g2 | provides: base toggle]  
- **Evidence**: Clicking button E (g2, initial value 0) in the first step changes it to 1. No other g2 clicks are observed, but this aligns with the base toggle behavior.

#### **Glyph g3**
- **Rule**: [reuse skill: toggle-clicked-cell | when: clicking g3 | provides: base toggle]. If the clicked cell is **1**, flip its **left neighbor** (if within bounds).  
- **Evidence**:
  - **Step 2**: Clicking D (g3, value 1) flips D to 0. No change to its left neighbor C (value 0), possibly due to boundary conditions or unobserved neighbor interactions.
  - **Step 4**: Clicking C (g3, value 1) flips C to 0 and its left neighbor B (value 1) to 0. This matches the rule.
  - **Step 3**: Clicking C (g3, value 0) flips C to 1. No change to B (value 1), consistent with the rule (only flip the clicked cell when value is 0).

#### **Application Procedure**
1. [reuse skill: toggle-clicked-cell | when: clicking g1/g2 | provides: base toggle]
2. **For g3**: 
   - If the clicked cell is **1**, flip its **left neighbor** (if within bounds)

#### **Unresolved Cases**
- **Boundary Conditions**: The rule for g3 may not apply to cells on the left edge (e.g., button A), where there is no left neighbor. The absence of such cases in the trajectory prevents definitive confirmation.
- **Neighbor Interactions**: The rule for g3 assumes left neighbor interaction, but other neighbor stencils (e.g., right, up, down) are not tested in the trajectory.

#### **Example Prediction**
**Scenario**: Clicking button B (g3, value 1) on a board where B is 1 and its left neighbor A is 0.  
- **Result**: B flips to 0 (via base toggle), and A flips to 1 (via g3 left neighbor rule). If A is on the edge, only B flips.
