---
name: state-prediction-p02-h16
description: |
  Skill Output
---

### Skill Output

#### **Glyph g1 Rules**
- **Rule:** When a cell with glyph `g1` is clicked, it **flips** (0→1 or 1→0). No neighbors are affected.
- **Evidence:** 
  - Clicking `H` (g1, value 1) → flips to 0 (no neighbors changed).
  - Clicking `A` (g1, value 0) → flips to 1 (no neighbors changed).
  - Clicking `A` again (g1, value 1) → flips to 0 (no neighbors changed).
- **Unresolved:** No evidence for neighbor interactions with `g1`.

#### **Glyph g3 Rules**
- **Rule:** When a cell with glyph `g3` is clicked, it **flips** (0→1 or 1→0). No neighbors are affected.
- **Evidence:** 
  - Clicking `B` (g3, value 0) → flips to 1 (no neighbors changed).
  - Clicking `B` again (g3, value 1) → flips to 0 (no neighbors changed).
- **Unresolved:** No evidence for neighbor interactions with `g3`.

#### **Glyph g2 Rules**
- **Rule:** **Unknown**. No clicks on `g2` cells were recorded in the trajectory. No changes to `g2` cells (C, D, E) were observed in the final state, suggesting no rule activation.
- **Unresolved:** Cannot infer rules for `g2` from the given data.

---

### **Application Procedure**
1. **For g1 or g3:** Clicking a cell with the glyph flips its value (0→1 or 1→0). No neighbors are modified.
2. **For g2:** No rule can be determined from the provided trajectory. Further observations are required to infer its behavior.

**Note:** The rules for `g1` and `g3` are based on observed flips without neighbor interactions. The absence of `g2` clicks and changes suggests no rule applies to it in this context.
