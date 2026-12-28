---
name: state-prediction-p07-h06
description: |
  When to use state-prediction-p07-h06.
---

# state-prediction-p07-h06
description: Skill Output

### Skill Output

#### **Rules for Glyphs g1, g2, and g3**

**g1**  
- **Transition Rule**: When clicked (value 1), [reuse skill: base-cell-flip | when: clicking any glyph (g1/g2/g3) | provides: toggling clicked cell (0↔1) without neighbor effects]. If the cell has a **right neighbor**, set it to 0.  
- **Supporting Evidence**: Clicking **A (g1)** changed A from 1→0 and B from 1→0. This matches the rule: A flips, and B (right neighbor) becomes 0.

**g2**  
- **Transition Rule**: When clicked (value 1), [reuse skill: base-cell-flip | when: clicking any glyph (g1/g2/g3) | provides: toggling clicked cell (0↔1) without neighbor effects]. If the cell has a **right neighbor**, set it to 0.  
- **Supporting Evidence**: Clicking **H (g2)** changed H from 1→0 and I from 1→0. This matches the rule: H flips, and I (right neighbor) becomes 0.

**g3**  
- **Transition Rule**: When clicked (value 1), [reuse skill: base-cell-flip | when: clicking any glyph (g1/g2/g3) | provides: toggling clicked cell (0↔1) without neighbor effects]. If the cell has a **left neighbor**, set it to 1.  
- **Supporting Evidence**: Clicking **E (g3)** changed E from 1→0 and D from 0→1. This matches the rule: E flips, and D (left neighbor) becomes 1.  
- **Unverified Case**: Clicking **D (g3)** changed D from 1→0, but C (left neighbor) remained 0. This contradicts the rule, suggesting the rule may apply only to certain positions or neighbors.

---

#### **Application Procedure**

1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check the cell's original value** (0 or 1).  
3. **Apply the rule**:  
   - **g1/g2**: [reuse skill: base-cell-flip | when: clicking any glyph (g1/g2/g3) | provides: toggling clicked cell (0↔1) without neighbor effects]. If the cell has a **right neighbor**, set it to 0.  
   - **g3**: [reuse skill: base-cell-flip | when: clicking any glyph (g1/g2/g3) | provides: toggling clicked cell (0↔1) without neighbor effects]. If the cell has a **left neighbor**, set it to 1.  
4. **Apply changes simultaneously** using the original board state (before the click).  
5. **Clip at boundaries**: If the cell is at the edge, ignore out-of-bounds neighbors.  

---

#### **Unresolved Cases**  
- The rule for **g3** may not apply to all positions (e.g., D in the second step). Further observations are needed to confirm consistency.  
- The rule for **g1/g2** assumes the right neighbor exists, but this may not hold for cells in the last column.  

```text
# Base Cell Flip Reuse Reference

[reuse skill: base-cell-flip | when: clicking any glyph (g1/g2/g3) | provides: toggling clicked cell (0↔1) without neighbor effects]
