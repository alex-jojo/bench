---
name: state-prediction-p02-h09
description: |
  Skill for Glyph-Specific Transition Rules with Shared Toggle Operation
---

### Skill for Glyph-Specific Transition Rules with Shared Toggle Operation

#### **Purpose**
Apply glyph-specific transition rules after toggling the clicked cell using a shared `toggle-cell` operation.

#### **When to Use**
- When handling glyph-specific state transitions (g1/g2/g3)
- After using the `toggle-cell` skill to invert the clicked cell's value

#### **Inputs / Expected Context**
- A 3x3 grid with cells labeled A-I (row-major order)
- Each cell has a value (0 or 1) and a glyph (g1/g2/g3)
- The original board state must be used for simultaneous updates

#### **Workflow**
1. **Identify the clicked cell's position (A-I) and original value**
2. [reuse skill: toggle-cell | when: cell is clicked | provides: toggle the cell]
3. **Apply glyph-specific rules based on the original value**:
   - **For g1**:
     - If original value was **0**, toggle the **cell to its right** (if within bounds)
     - If original value was **1**, no additional action
   - **For g2**:
     - If original value was **1**, no additional action
     - If original value was **0**, no observed behavior
   - **For g3**:
     - Always toggle **itself** (handled by `toggle-cell`)
     - No additional action required

#### **Verification**
- Confirm the clicked cell's value has flipped via `toggle-cell`
- Validate glyph-specific rules apply based on original value
- Ensure neighboring cells remain unchanged unless explicitly toggled

#### **Constraints / Guardrails**
- Only the clicked cell is modified by `toggle-cell`
- Glyph-specific rules must use the original board state for decisions
- No cascading or chained interactions
- Edge cases (e.g., rightmost column for g1) follow the same rules

#### **Output**
- The clicked cell's value is inverted via `toggle-cell`
- Glyph-specific rules modify additional cells as defined
- All changes occur simultaneously using the original board state
