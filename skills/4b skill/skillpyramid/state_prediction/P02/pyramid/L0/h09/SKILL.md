---
name: state-prediction-p02-h09
description: |
  State-Transition Rules for Glyphs g1, g2, and g3
---

```markdown
# State-Transition Rules for Glyphs g1, g2, and g3

## Supported Rules

### **g1**
- **Action**: Clicking a `g1` cell **flips** its value (0 ↔ 1).
- **Neighbor Effects**:
  - If the clicked cell is **0** and a neighbor is **1**, the neighbor **remains 1**.
  - If the clicked cell is **1** and a neighbor is **1**, the neighbor **becomes 0**.
- **Boundary Behavior**: Neighbors outside the board are not affected.

### **g2**
- **Action**: Clicking a `g2` cell **flips** its value (0 ↔ 1).
- **Neighbor Effects**: No changes to neighbors.
- **Boundary Behavior**: Neighbors outside the board are not affected.

### **g3**
- **Action**: Clicking a `g3` cell **flips** its value (0 ↔ 1).
- **Neighbor Effects**:
  - If the clicked cell is **1**, all neighbors **set to 0** (regardless of their original value).
  - If the clicked cell is **0**, neighbors **remain unchanged**.
- **Boundary Behavior**: Neighbors outside the board are not affected.

## Unresolved Cases
- **g1**: No evidence for cases where the clicked cell is **1** and the neighbor is **0** (neighbor remains 0, as per rule).
- **g3**: No evidence for cases where the clicked cell is **0** and a neighbor is **1** (neighbor remains 1, as per rule).

## Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the clicked cell's value** (0 or 1).
3. **Apply the rule**:
   - For **g1**: Flip the clicked cell. Update neighbors based on the (clicked, neighbor) pair.
   - For **g2**: Flip the clicked cell. No neighbor changes.
   - For **g3**: Flip the clicked cell. If the clicked cell is **1**, set all neighbors to **0**.
4. **Apply changes simultaneously** using the original board state before the click.

## Evidence from Trajectory H09
- **g1**: Confirmed in step 4 (clicking H, which is g1, flipped from 0→1 with neighbors G and I remaining 1).
- **g2**: Confirmed in step 1 (clicking E, which is g2, flipped from 1→0 with no neighbor changes).
- **g3**: Confirmed in steps 2–3 (clicking B, g3, toggled between 0→1 and 1→0 with no neighbor changes), and step 5 (clicking G, g3, flipped from 1→0 and set neighbor H from 1→0).
```
