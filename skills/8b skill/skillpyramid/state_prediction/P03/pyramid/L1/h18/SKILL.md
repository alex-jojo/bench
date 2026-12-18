---
name: state-prediction-p03-h18
description: |
  Skill for Transition Rules in P03 Instance with Reused Toggle Operation
---

# Skill for Transition Rules in P03 Instance

## Glyph Rules and Application

### **g1 Rule**
- **Effect**: Clicking a g1 cell **applies the toggle-cell skill to the clicked cell**.
- **Applicability**: Always applies. No neighbor interaction.
- **Evidence**: Clicking H (g1) when it was 1 changed it to 0. No neighbor changes observed.
- **Boundary Handling**: If the cell is on the edge (e.g., A, B, D, E, G, H), only the cell is toggled.

### **g2 Rule**
- **Effect**: Clicking a g2 cell **applies the toggle-cell skill to the clicked cell** and **flips its left neighbor** (if it exists).
- **Applicability**: Always applies. Left neighbor is flipped regardless of its value.
- **Evidence**: Clicking C (g2) when it was 1 toggled itself to 0 and left neighbor B (1) to 0. No other neighbor changes observed.
- **Boundary Handling**: If the cell is in column 1 (e.g., A, B), the left neighbor does not exist; only the cell is toggled. This scenario is untested in the provided data.

### **g3 Rule**
- **Effect**: Clicking a g3 cell **applies the toggle-cell skill to the clicked cell**.
- **Applicability**: Always applies. No neighbor interaction.
- **Evidence**: Clicking D (g3) when it was 1 changed it to 0. Clicking G (g3) when it was 0 changed it to 1. No neighbor changes observed.
- **Boundary Handling**: If the cell is on the edge, only the cell is toggled.

## Application Procedure
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3).
2. **Check the original state** of the clicked cell and its neighbors (if applicable).
3. **Apply the rule**:
   - For **g1**: [reuse skill: toggle-cell | when: g1 click] on the clicked cell.
   - For **g2**: [reuse skill: toggle-cell | when: g2 click] on the clicked cell and flip the left neighbor (if it exists).
   - For **g3**: [reuse skill: toggle-cell | when: g3 click] on the clicked cell.
4. **Simultaneously update** all affected cells using the original board state before the click.
5. **Clip boundary interactions** (e.g., no left neighbor for column 1 cells).

## Uncertainties
- **g2 on column 1**: The rule assumes only the cell is toggled, but this case is untested in the provided data.
- **Neighbor interactions for g1/g3**: No evidence of neighbor effects, so rules are confirmed to apply only to the clicked cell.
