---
name: state-prediction-p12-h04
description: |
  Skill Output with reuse of cell-flip-base for universal cell flipping
---

### Skill Output

**Supported Rules for Glyphs g1, g2, and g3**

#### **Glyph g2**
- **Rule**: When a g2 cell is clicked, the following occurs:
  - [reuse skill: cell-flip-base | when: clicked cell is clicked | provides: flip clicked cell]
  - **If the clicked cell is 1**:
    - The clicked cell flips (0 → 1 or 1 → 0).
    - The cell **above** (if exists) flips.
  - **If the clicked cell is 0**:
    - The clicked cell flips.
    - The cell **below** (if exists) flips.
- **Applicability**: This rule applies to all g2 cells, regardless of their position on the board.
- **Example**: Clicking D (g2, value 1) flips D and the cell above (A). Clicking A (g2, value 0) flips A and the cell below (G).

#### **Glyph g1**
- **Rule**: Not fully determined from the provided trajectory. No explicit transitions for g1 were observed in the recorded attempts.
- **Applicability**: The rule for g1 is unknown based on the given data. Further observations or experiments are required to infer its behavior.
- **Unresolved Cases**: The rules for g1 cannot be confirmed from the current trajectory.

#### **Glyph g3**
- **Rule**: Not fully determined from the provided trajectory. No explicit transitions for g3 were observed in the recorded attempts.
- **Applicability**: The rule for g3 is unknown based on the given data. Further observations or experiments are required to infer its behavior.
- **Unresolved Cases**: The rules for g3 cannot be confirmed from the current trajectory.

**Application Procedure**  
1. **For g2**:
   - Click a g2 cell.
   - [reuse skill: cell-flip-base | when: clicked cell is clicked | provides: flip clicked cell]
   - If the cell is **1**, flip it and the cell **above** (if within bounds).
   - If the cell is **0**, flip it and the cell **below** (if within bounds).
2. **For g1 and g3**:
   - No confirmed rules are available. Further experiments are needed to determine their behavior.

**Unresolved Cases**  
- The rules for g1 and g3 are not determined from the provided trajectory. The recorded attempts only involve g2, so their behavior remains unknown.  
- The skill is based on the observed transitions for g2 and assumes that g1 and g3 may follow similar patterns, but this is not confirmed.  

**Trajectory ID and Observations**  
- **Trajectory H04**: The rules for g2 were inferred from the transitions in this trajectory. No transitions for g1 or g3 were observed, leading to unresolved cases for these glyphs.

**Verification**  
- Confirm the clicked cell's value has toggled (0 ↔ 1) via [reuse skill: cell-flip-base].
- Verify no unintended state changes to non-clicked cells beyond glyph-specific neighbor rules.

**Constraints / Guardrails**  
- The base operation [reuse skill: cell-flip-base] handles only the clicked cell flip; glyph-specific rules manage neighbor effects (e.g., g1 affects right/down, g2 affects up/left, g3 affects left/down).
- Boundary conditions (out-of-bounds neighbors) are ignored per the base skill's constraints.
- This skill does not redefine glyph-specific neighbor rules but delegates to their confirmed implementations.
