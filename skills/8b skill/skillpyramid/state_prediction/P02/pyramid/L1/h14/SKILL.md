---
name: state-prediction-p02-h14
description: |
  Skill: Transition Rules for Glyphs g1, g2, and g3 with Cell Toggling
---

### Skill: Transition Rules for Glyphs g1, g2, and g3 with Cell Toggling

#### **Glyph g1**
- **Rule**: Clicking a g1 cell toggles the cell itself (state 0 → 1 or 1 → 0). Apply this rule only if the cell is in state 0.
- **Evidence**: 
  - Clicking **H** (g1, state 0) changed it from 0 to 1.
  - Clicking **F** (g1, state 0) changed it from 0 to 1.
  - Clicking **A** (g1, state 0) changed it from 0 to 1.
- **Applicability**: This rule applies when a g1 cell is in state 0. Clicking it toggles it to 1. No evidence exists for g1 in state 1.

#### **Glyph g2**
- **Rule**: Clicking a g2 cell when it is 1 toggles all cells to 0.
- **Evidence**: 
  - Clicking **E** (g2, state 1) changed the entire board from `000010000` to `000000000`.
- **Applicability**: This rule applies only when a g2 cell is in state 1. No evidence exists for g2 in state 0 or other behaviors.

#### **Glyph g3**
- **Rule**: Clicking a g3 cell when it is 1 toggles the cell itself (state 1 → 0). Apply this rule only if the cell is in state 1.
- **Evidence**: 
  - Clicking **I** (g3, state 1) changed it from 1 to 0.
- **Applicability**: This rule applies when a g3 cell is in state 1. No evidence exists for g3 in state 0 or other behaviors.

---

### **Unresolved Cases**
- **g1 in state 1**: No examples exist to determine the effect of clicking a g1 cell when it is 1.
- **g2 in state 0**: No examples exist to determine the effect of clicking a g2 cell when it is 0.
- **g3 in state 0**: No examples exist to determine the effect of clicking a g3 cell when it is 0.
- **Boundary effects**: The rules assume no boundary clipping for g1 and g3, but the g2 rule (toggling all cells) implicitly includes boundary clipping.

---

### **Application Procedure**
1. **For g1**: 
   - Check if the cell is in state 0.
   - If yes, [reuse skill: toggle-cell | when: cell is 0 | provides: toggle].
2. **For g2**: 
   - Check if the cell is in state 1.
   - If yes, toggle all cells to 0.
3. **For g3**: 
   - Check if the cell is in state 1.
   - If yes, [reuse skill: toggle-cell | when: cell is 1 | provides: toggle].

**Note**: These rules are derived from the single trajectory provided and may not generalize to all scenarios. Additional testing is required for unexplored cases.
