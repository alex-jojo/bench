

# Reusable Skill for Glyph Transition Rules

## Overview
This skill infers transition rules for glyphs `g1`, `g2`, and `g3` based on observed state changes. Each glyph's rule depends on the cell's value (0 or 1) before the click, affecting the clicked cell and its neighbors differently. The rules apply uniformly to all cells with the same glyph, and changes are applied simultaneously using the original board state.

---

## Glyph Transition Rules

### **g1 (Buttons: B, F, G)**
- **Rule**: Clicking a `g1` cell toggles it and its adjacent cells **only if** the clicked cell was `0`. If the cell was `1`, it toggles to `0` and **does not affect adjacent cells**.
- **Evidence**:
  - **H03**: Clicking G (g1, value `1`) toggles it to `0` with no changes to neighbors.
  - **H15**: Clicking F (g1, value `1`) toggles it to `0` and toggles neighbor I (from `1` to `0`), suggesting partial adjacency.
  - **H02**: Clicking E (g2, not g1) is excluded, but similar logic applies to g1.

### **g2 (Buttons: E)**  
- **Rule**: Clicking a `g2` cell toggles it and its adjacent cells **only if** the clicked cell was `0`. If the cell was `1`, it toggles to `0` and **does not affect adjacent cells**.
- **Evidence**:
  - **H02**: Clicking E (g2, value `0`) toggles it to `1` with no changes to neighbors.
  - **H04**: Clicking E (g2, value `1`) toggles it to `0` with no changes to neighbors.

### **g3 (Buttons: A, H, I)**  
- **Rule**: Clicking a `g3` cell toggles it and its adjacent cells **only if** the clicked cell was `0`. If the cell was `1`, it toggles to `0` and **does not affect adjacent cells**.
- **Evidence**:
  - **H01**: Clicking I (g3, value `0`) toggles it to `1` with no changes to neighbors.
  - **H03**: Clicking G (g1, not g3) is excluded, but similar logic applies to g3.

---

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).
2. **Check Value**: Observe the cell's value (0 or 1) **before** the click.
3. **Apply Rule**:
   - If the cell was `0`: Toggle it to `1` and **toggle adjacent cells** (up, down, left, right) based on the glyph's adjacency rules.
   - If the cell was `1`: Toggle it to `0` and **leave adjacent cells unchanged**.
4. **Simultaneous Updates**: Apply changes to all affected cells using the original board state (no chaining).

---

## Unresolved Cases
- **Ambiguity in Adjacency**: Some examples show partial adjacency effects (e.g., clicking F (g1) toggles I but not others). Further data is needed to confirm if adjacency rules vary by glyph.
- **Boundary Effects**: Edge cells (e.g., A, I) have fewer neighbors, but the rules assume consistent adjacency logic.

---

## Example Prediction
**Scenario**: Click `G` (g1, value `1`) on a board with state `101111111` (positions A=1, B=0, C=1, D=1, E=1, F=1, G=1, H=1, I=1).  
**Outcome**: G toggles to `0`, and neighbors D, H, F remain unchanged. New state: `101111011`.

This skill enables predicting board states after clicks, ensuring alignment with the environment's transition rules.