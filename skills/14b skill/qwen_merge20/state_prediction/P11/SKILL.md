

# Skill for Instance P11

## Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the clicked cell's value** (0 or 1) before the click.
3. **Apply the glyph-specific rule** based on the value:
   - **g1**:
     - **If clicked on 0**: Flip the clicked cell and its **down neighbor** (if within bounds).
     - **If clicked on 1**: Flip the clicked cell only.
   - **g2**:
     - **Always flip the clicked cell only**, regardless of its value (0 or 1).
   - **g3**:
     - **If clicked on 0**: Flip the clicked cell only.
     - **If clicked on 1**: Flip the clicked cell and its **right neighbor** (if within bounds).
4. **Update the board simultaneously** using the original state. Clip changes at board boundaries (no out-of-bounds updates). Do not trigger chained clicks.

---

## Conditional Rules
- **g1**:
  - **0 → Flip self and down neighbor** (if exists).
  - **1 → Flip self only**.
- **g2**:
  - **0 or 1 → Flip self only**.
- **g3**:
  - **0 → Flip self only**.
  - **1 → Flip self and right neighbor** (if exists).

---

## Unresolved Cases
- **g1's neighbor effect** when clicked on **0**: Some sources mention flipping the **right** or **diagonally down-right** neighbor instead of the **down** neighbor. This discrepancy remains unconfirmed.
- **g3's neighbor effect** when clicked on **1**: Some sources indicate the **right neighbor** is flipped only if it was **0**, while others suggest it is always flipped. This behavior is inconsistent and requires further validation.
- **g2's neighbor effects**: A few sources (e.g., H03, H07) suggest neighbor changes when g2 is clicked on **0**, but the majority of evidence supports **no neighbor changes** for g2. This conflict remains unresolved.

---

## Notes
- Rules apply independently of the goal or remaining clicks.
- Updates are applied simultaneously using the original board state.
- **Boundary clipping** ensures no out-of-bounds neighbor updates (e.g., right edge cells have no right neighbor, and bottom row cells have no down neighbor).