---
name: state-prediction-p02-h18
description: |
  Skill Output with shared toggle-cell operation
---

### Skill Output

#### **Glyph g1 (Buttons: A, F, H)**
- **Rule**: Clicking a g1 cell toggles itself ([reuse skill: toggle-cell | when: g1 cell clicked | provides: cell toggle]) and the **down neighbor** if the original value was **1**.
- **Supporting Evidence**:
  - **Step 1**: Clicking F (g1, value 1) toggles F to 0 and I (down neighbor) to 1.
  - **Boundary Case**: Clicking I (g1, value 1) toggles itself only (no down neighbor).

---

#### **Glyph g2 (Buttons: C, D, E)**
- **Rule**: Clicking a g2 cell toggles itself ([reuse skill: toggle-cell | when: g2 cell clicked | provides: cell toggle]) and the **down-left neighbor** if the original value was **0**.
- **Supporting Evidence**:
  - **Step 6**: Clicking E (g2, value 0) toggles E to 1 and G (down-left neighbor) to 0.
  - **Step 7**: Clicking C (g2, value 1) toggles itself to 0 (no other changes).

---

#### **Glyph g3 (Buttons: B, G, I)**
- **Rule**: Clicking a g3 cell toggles itself ([reuse skill: toggle-cell | when: g3 cell clicked | provides: cell toggle]) and the **right neighbor** if the original value was **1**.
- **Supporting Evidence**:
  - **Step 2**: Clicking B (g3, value 0) toggles itself to 1 (no other changes).
  - **Step 5**: Clicking G (g3, value 1) toggles G to 0 and H (right neighbor) to 0.
  - **Boundary Case**: Clicking I (g3, value 1) toggles itself only (no right neighbor).

---

### **Unresolved Cases**
- **Boundary Conditions**: Neighbor toggles are skipped if the cell is at the edge (e.g., no down neighbor for I).
- **Untested Scenarios**: Rules assume neighbors exist for certain directions. Edge cases remain unvalidated but follow the original logic.
