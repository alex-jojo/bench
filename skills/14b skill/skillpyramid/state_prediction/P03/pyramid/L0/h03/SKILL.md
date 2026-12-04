---
name: state-prediction-p03-h03
description: |
  Provisional Skill for Instance P03
---

### Provisional Skill for Instance P03

#### **Glyph g1**
- **Observed Behavior**: Clicking **B** (g1, value 0) toggles its value to 1.
- **Supporting Evidence**: Step 1 of trajectory H03 shows a single example where clicking a g1 cell (B) changes its value from 0 to 1.
- **Unconfirmed Possibilities**: The rule for g1 is not fully established. It is unclear whether clicking a g1 cell with value 1 would also toggle it (as seen for g2 and g3) or if it might affect neighboring cells. This requires further testing.
- **Application**: If a g1 cell is clicked, assume it toggles its own value. However, this rule is provisional and may require validation with additional observations.

#### **Glyph g2**
- **Observed Behavior**: Clicking **F** (g2, value 0) toggles it to 1. Clicking **A** (g2, value 1) toggles it to 0.
- **Supporting Evidence**: Steps 3 and 8 of trajectory H03 confirm that clicking g2 cells toggles their value regardless of their initial state.
- **Unconfirmed Possibilities**: None. The rule is consistent across two examples and applies to both 0 and 1.
- **Application**: Clicking a g2 cell toggles its value. This rule applies to all g2 cells simultaneously, using the original board state.

#### **Glyph g3**
- **Observed Behavior**: Clicking **D** (g3, value 1 → 0), **E** (g3, value 1 → 0), **G** (g3, value 0 → 1), and **E** (g3, value 0 → 1) toggles the clicked cell.
- **Supporting Evidence**: Steps 2, 4, 5, 6, and 7 of trajectory H03 show that clicking g3 cells consistently toggles their value, regardless of whether they were 0 or 1.
- **Unconfirmed Possibilities**: None. The rule is confirmed by multiple examples and applies uniformly.
- **Application**: Clicking a g3 cell toggles its value. This rule applies to all g3 cells simultaneously, using the original board state.

---

### **Summary of Rules**
- **g1**: Provisional rule — toggle the clicked cell. Requires further testing to confirm.
- **g2**: Toggle the clicked cell. Confirmed by two examples.
- **g3**: Toggle the clicked cell. Confirmed by five examples.

### **Application Procedure**
To predict the board after a click:
1. Identify the glyph of the clicked cell.
2. If the glyph is **g2** or **g3**, toggle the clicked cell's value (0 ↔ 1).
3. If the glyph is **g1**, toggle the clicked cell's value (provisional rule).
4. Apply all changes simultaneously using the original board state before the click.
5. Clip changes at board boundaries (no out-of-bounds effects).
