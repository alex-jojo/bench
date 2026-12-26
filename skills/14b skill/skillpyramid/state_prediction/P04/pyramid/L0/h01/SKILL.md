---
name: state-prediction-p04-h01
description: |
  Skill for Instance P04
---

### Skill for Instance P04

#### **g1 (Glyph g1)**
- **Observations**: Clicking **D** (g1) in the final step (value `1`) flips it to `0` with no neighboring changes. No other clicks on g1 were recorded.
- **Inferred Rule**: When **g1 is clicked on a cell with value 1**, it **flips itself** to `0`. No neighbors are affected.
- **Application**: Clicking a g1 cell with value `1` will flip it to `0`. If clicked on `0`, the rule is untested (no evidence).

#### **g2 (Glyph g2)**
- **Observations**: Clicking **H** (g2) in the first step (value `1`) flips it to `0` with no neighboring changes. No other clicks on g2 were recorded.
- **Inferred Rule**: When **g2 is clicked on a cell with value 1**, it **flips itself** to `0`. No neighbors are affected.
- **Application**: Clicking a g2 cell with value `1` will flip it to `0`. If clicked on `0`, the rule is untested (no evidence).

#### **g3 (Glyph g3)**
- **Observations**: 
  - Clicking **E** (g3) on value `1` flipped **E** to `0` and **D** (up neighbor) from `0` to `1`.
  - Clicking **C** (g3) on value `1` flipped **C** to `0` and **B** (left neighbor) from `0` to `1`.
- **Inferred Rule**: When **g3 is clicked on a cell with value 1**, it **flips itself** to `0` and **flips the up neighbor** (if exists) or **left neighbor** (if up neighbor does not exist) based on position. The neighbor's final value is determined by the rule: for (clicked=1, neighbor=0), the neighbor flips to `1`; for (clicked=1, neighbor=1), the neighbor flips to `0` (untested).
- **Application**: Click a g3 cell with value `1` to flip it to `0` and the relevant neighbor (up or left, depending on position). If the neighbor is `0`, it becomes `1`; if `1`, it becomes `0`.

#### **Unresolved Cases**
- No evidence exists for clicking g1 or g2 on `0`, or g3 on `0` or when neighbors are `1`. The rules for these scenarios remain untested and uncertain.
