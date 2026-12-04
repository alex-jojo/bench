---
name: state-prediction-p04-h12
description: |
  Skill for Instance P04
---

### Skill for Instance P04

#### **g1 (Glyph Transition Rule)**
- **Rule**: Clicking a `g1` cell toggles its own state (0 ↔ 1), regardless of its current value.
- **Evidence**:
  - **Step 1**: Clicking `I` (g1, value 1) changed it to 0.
  - **Step 2**: Clicking `G` (g1, value 0) changed it to 1.
  - **Step 3**: Clicking `I` (g1, value 0) changed it to 1.
- **Application**: Toggle the clicked cell's state. Boundary clipping applies if the cell is on an edge (no effect on non-existent neighbors).

#### **g2 (Glyph Transition Rule)**
- **Rule**: Clicking a `g2` cell **when it is 0** toggles itself and its **right neighbor**. The effect is applied **simultaneously** using the original board state.
- **Evidence**:
  - **Step 5**: Clicking `H` (g2, value 0) toggled `H` (0 → 1) and its right neighbor `I` (1 → 0).
- **Unresolved**: No evidence for `g2` clicked on 1. The rule may differ for 1s, but this remains untested.

#### **g3 (Glyph Transition Rule)**
- **Rule**: Clicking a `g3` cell **when it is 1** toggles itself and its **left neighbor**. The effect is applied **simultaneously** using the original board state.
- **Evidence**:
  - **Step 4**: Clicking `C` (g3, value 1) toggled `C` (1 → 0) and its left neighbor `B` (0 → 1).
- **Unresolved**: No evidence for `g3` clicked on 0. The rule may differ for 0s, but this remains untested.

---

### **Application Procedure**
1. **Identify the clicked cell's glyph and its pre-click value (0 or 1)**.
2. **Apply the corresponding rule**:
   - **g1**: Toggle the clicked cell (no neighbor changes).
   - **g2**: If the cell is 0, toggle itself and the right neighbor (if within bounds).
   - **g3**: If the cell is 1, toggle itself and the left neighbor (if within bounds).
3. **Clip changes at board boundaries** (ignore out-of-bounds neighbors).
4. **Update the board state simultaneously** using the original pre-click values. Do not trigger chained clicks.

---

### **Limitations**
- **g2 and g3** rules are only confirmed for specific pre-click states (0 for g2, 1 for g3). Their behavior for unobserved states (g2 on 1, g3 on 0) is unknown and requires further testing.
- **g1** is fully determined by the evidence.
