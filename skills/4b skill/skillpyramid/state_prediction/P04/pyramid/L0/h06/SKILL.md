---
name: state-prediction-p04-h06
description: |
  Skill for Instance P04
---

```markdown
# Skill for Instance P04

## Supported Rules

### g1
- **Action**: Click a cell with glyph g1.
- **Effect**: The clicked cell **flips** (0→1 or 1→0). **No neighbors are affected**.
- **Supporting Evidence**: 
  - Clicking D (g1) changed from 1→0 with no neighbor changes.
  - Clicking F (g1) changed from 1→0 with no neighbor changes.
  - Clicking I (g1) changed from 1→0 with no neighbor changes.
  - Clicking D (g1) again changed from 0→1 with no neighbor changes.

### g2
- **Action**: Click a cell with glyph g2.
- **Effect**: The clicked cell **flips** (0→1 or 1→0). **No neighbors are affected**.
- **Supporting Evidence**: 
  - Clicking H (g2) changed from 0→1 with no neighbor changes.
  - Clicking B (g2) changed from 1→0 with no neighbor changes.
  - Clicking F (g2) changed from 1→0 with no neighbor changes.

### g3
- **Action**: Click a cell with glyph g3.
- **Effect**: The clicked cell **flips** (0→1 or 1→0). The **down neighbor** also **flips** (0→1 or 1→0).
- **Supporting Evidence**: 
  - Clicking A (g3) changed from 0→1, and the down neighbor D (0→1) flipped.

## Unresolved Cases
- The rule for g3 is based on a single observed example (A → D flip). No other g3 clicks in the trajectory confirm this rule.
- The behavior of g1 and g2 is consistent across all observed clicks, but no further evidence is provided to distinguish them from each other.

## Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the clicked cell's state** (0 or 1) before the click.
3. **Apply the rule**:
   - For g1 or g2: Flip the clicked cell.
   - For g3: Flip the clicked cell and its **down neighbor**.
4. **Apply changes simultaneously** using the original board state.
5. **Clip at boundaries** and ignore out-of-bounds neighbors.
```
