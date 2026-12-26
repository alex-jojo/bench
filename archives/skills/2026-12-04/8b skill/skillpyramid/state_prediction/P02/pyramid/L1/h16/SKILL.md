---
name: state-prediction-p02-h16
description: |
  Skill: Cell Toggling by Glyph with Reusable Toggle Operation
---

### Skill: Cell Toggling by Glyph with Reusable Toggle Operation

#### **Purpose**
Toggle the clicked cell's state between 0 and 1 based on its glyph type, using a reusable `toggle-cell` operation for the core state inversion.

#### **When to Use**
- When a cell with any glyph (g1/g2/g3) is clicked
- When the task requires isolating cell state changes from neighbors

#### **Inputs / Expected Context**
- A 3x3 grid with cells labeled A-I (row-major order)
- Each cell has a value (0 or 1) and a glyph (g1/g2/g3)
- The original board state must be used for simultaneous updates

#### **Workflow**
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1/g2/g3).  
2. **[reuse skill: toggle-cell | when: cell is clicked | provides: toggle the cell's value]**  
3. **Apply Changes**: Use the original board state to apply the toggle operation.  
4. **Boundary Handling**: Ensure edge cells only affect themselves (no neighbor toggling).  

#### **Verification**
- Confirm the clicked cell's value has flipped  
- Ensure neighboring cells remain unchanged  
- Validate that all updates occur simultaneously  

#### **Constraints / Guardrails**
- No boundary-specific effects (edges behave like interior cells)  
- No cascading or chained interactions  
- Only the clicked cell is modified  

#### **Output**
- The clicked cell's value is inverted (0 ↔ 1)  
- All other cells remain in their original state
