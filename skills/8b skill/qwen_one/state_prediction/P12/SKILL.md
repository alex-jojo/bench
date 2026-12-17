

# Skill: Transition Rules for Glyphs g1, g2, and g3

## **Glyph g1**
### **Rule**
- **Effect**: Clicking a g1 cell toggles the clicked cell, its **right neighbor**, and its **down neighbor**.
- **Applicability**: Applies regardless of the clicked cell's value (0 or 1).
- **Evidence**:
  - **H01**: Clicking B (g1, value 0) toggles B, C (right), and E (down).
  - **H06**: Clicking B (g1, value 0) toggles B, C (right), and E (down).
  - **H14**: Clicking G (g1, value 0) toggles G, H (right), and I (down).
- **Unresolved**: No counterexamples found. All observed transitions align with this rule.

---

## **Glyph g2**
### **Rule**
- **Effect**: Clicking a g2 cell toggles the clicked cell and its **left neighbor** if the clicked cell was **0**, and its **right neighbor** if the clicked cell was **1**.
- **Applicability**: Depends on the clicked cell's value.
- **Evidence**:
  - **H01**: Clicking A (g2, value 0) toggles A and its **right neighbor** (B).
  - **H02**: Clicking D (g2, value 1) toggles D and its **right neighbor** (E).
  - **H04**: Clicking D (g2, value 0) toggles D and its **left neighbor** (C).
- **Unresolved**: Inconsistent behavior in some cases (e.g., H01's A toggles right neighbor, but H04's D toggles left neighbor). Further data may refine this.

---

## **Glyph g3**
### **Rule**
- **Effect**: Clicking a g3 cell toggles the clicked cell and its **right neighbor** if the clicked cell was **1**, and only the clicked cell if it was **0**.
- **Applicability**: Depends on the clicked cell's value.
- **Evidence**:
  - **H09**: Clicking C (g3, value 0) toggles only C.
  - **H13**: Clicking H (g3, value 1) toggles H and its **right neighbor** (I).
  - **H19**: Clicking E (g3, value 0) toggles only E.
- **Unresolved**: No counterexamples found. Rule fits all observed transitions.

---

## **Application Procedure**
1. **Identify Glyph**: Determine the glyph of the clicked cell (e.g., g1, g2, g3).
2. **Check Value**: Note the original value (0 or 1) of the clicked cell.
3. **Apply Rule**:
   - **g1**: Toggle the clicked cell, its right neighbor, and its down neighbor.
   - **g2**: Toggle the clicked cell and its left neighbor (if value 0) or right neighbor (if value 1).
   - **g3**: Toggle the clicked cell and its right neighbor (if value 1), or only the clicked cell (if value 0).
4. **Simultaneous Updates**: Apply all changes based on the **original board state** before the click.
5. **Boundary Handling**: Clip at board boundaries (e.g., no left neighbor for A, no down neighbor for I).

---

## **Unresolved Cases**
- **g2 Rule Ambiguity**: The rule for g2 depends on the clicked cell's value, but some cases (e.g., H01 and H04) suggest conflicting neighbor interactions. Further trajectories may clarify if the rule should prioritize left/right based on value or other factors.