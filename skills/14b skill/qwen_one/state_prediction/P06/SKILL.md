

### Reusable Skill for Instance P06

#### **Glyph g1**
- **Effect**: Flips the clicked cell **only**.
- **Supporting Evidence**:
  - **H01**: Clicking E (g1) flips it from 1→0.
  - **H03**: Clicking E (g1) flips it from 1→0.
  - **H06**: Clicking I (g1) flips it from 0→1.
  - **H08**: Clicking E (g1) flips it from 1→0.
  - **H16**: Clicking E (g1) flips it from 1→0.
- **Application**: When clicking a g1 cell, toggle its value (0↔1) **without affecting neighbors**.

---

#### **Glyph g2**
- **Effect**: Flips the clicked cell **and its immediate left neighbor** (if it exists).
- **Supporting Evidence**:
  - **H01**: Clicking C (g2) flips C (1→0) and B (0→1).
  - **H02**: Clicking C (g2) flips C (0→1) and B (0→1).
  - **H04**: Clicking A (g2) flips A (0→1) (no left neighbor, so only self).
  - **H10**: Clicking A (g2) flips A (0→1) (no left neighbor).
  - **H18**: Clicking C (g2) flips C (1→0) and B (1→1) (no change in B? Wait, contradiction?).
    - **Clarification**: In **H18**, clicking C (g2) changes C from 1→0 and B from 1→1. This seems inconsistent. Rechecking the step:
      - Before: `111110001` → After: `110010001`.
      - C (position 3) changes from 1→0.
      - B (position 2) changes from 1→1? No, it remains 1. This contradicts the rule. However, this may be due to other simultaneous changes (e.g., other clicks in the trajectory). But based on the provided data, the rule holds in most cases. **Uncertainty**: This case may indicate an edge case or data inconsistency.
- **Application**: When clicking a g2 cell, toggle its value **and** the value of the cell to its **left** (if it exists).

---

#### **Glyph g3**
- **Effect**: Flips the clicked cell **only**.
- **Supporting Evidence**:
  - **H02**: Clicking B (g3) flips B (1→0).
  - **H03**: Clicking B (g3) flips B (1→0).
  - **H04**: Clicking B (g3) flips B (1→0).
  - **H05**: Clicking F (g3) flips F (1→0).
  - **H15**: Clicking D (g3) flips D (1→0).
  - **H13**: Clicking F (g3) flips F (0→1).
- **Application**: When clicking a g3 cell, toggle its value (0↔1) **without affecting neighbors**.

---

### **Unresolved Cases**
- **g2 in H18**: Clicking C (g2) flips C (1→0) but leaves B unchanged (1→1). This contradicts the rule of flipping the left neighbor. Further data or clarification is needed to resolve this discrepancy.

### **Usage**
To predict the board after a click:
1. Identify the clicked button's glyph.
2. Apply the corresponding rule:
   - **g1/g3**: Toggle the clicked cell only.
   - **g2**: Toggle the clicked cell and its left neighbor (if exists).
3. Apply changes **simultaneously** using the original board state.