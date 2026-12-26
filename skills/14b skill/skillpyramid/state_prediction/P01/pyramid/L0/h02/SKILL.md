---
name: state-prediction-p01-h02
description: |
  Skill for Instance P01
---

### Skill for Instance P01

#### Glyph g1
**Evidence:**
- Clicking **H** (g1) when it was **1** flipped it to **0** (Trajectory H02, Step 1).
- Clicking **A** (g1) when it was **0** flipped it to **1** (Trajectory H02, Step 2).
- Clicking **H** again (g1) when it was **0** flipped it to **1** (Trajectory H02, Step 7).

**Rule:**  
When a **g1** cell is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbors are affected. This applies regardless of the clicked cell's original value (0 or 1).  

**Application:**  
To apply the rule for **g1**, simply invert the value of the clicked cell. No changes propagate to neighbors.

---

#### Glyph g2
**Evidence:**
- Clicking **F** (g2) when it was **0** flipped it to **1** (Trajectory H02, Step 5).
- Clicking **G** (g2) when it was **0** flipped it to **1** (Trajectory H02, Step 7).
- Clicking **E** (g2) when it was **1** (not observed in this trajectory) would hypothetically flip it to **0**.

**Rule:**  
When a **g2** cell is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbors are affected. This applies regardless of the clicked cell's original value (0 or 1).  

**Application:**  
To apply the rule for **g2**, simply invert the value of the clicked cell. No changes propagate to neighbors.

---

#### Glyph g3
**Evidence:**
- Clicking **B** (g3) when it was **0** flipped it to **1** (Trajectory H02, Step 3).
- Clicking **D** (g3) when it was **1** flipped it to **0** (Trajectory H02, Step 4).
- Clicking **C** (g3) when it was **1** would hypothetically flip it to **0**.

**Rule:**  
When a **g3** cell is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbors are affected. This applies regardless of the clicked cell's original value (0 or 1).  

**Application:**  
To apply the rule for **g3**, simply invert the value of the clicked cell. No changes propagate to neighbors.

---

### Summary
All three glyphs (**g1**, **g2**, **g3**) follow the same transition rule: **clicking a cell flips its own value (0 ↔ 1) without affecting neighbors**. This rule applies regardless of the clicked cell's original value (0 or 1) and is consistent across all observed steps in the trajectory. No evidence of neighbor interactions or differing rules for glyphs was found in this data.  

**Unresolved Cases:**  
- The problem statement implies differing rules for glyphs, but the observed data does not support this. Further observations with neighbor changes would be needed to confirm or refute this.  
- The rule for each glyph is currently indistinguishable from the others.
