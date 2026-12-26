---
name: state-prediction-q03-h17
description: |
  Provisional Skill for Key `K3` (Color `B`)
---

### Provisional Skill for Key `K3` (Color `B`)

**Supported Rules:**
1. **BOTH_LEFT (Both B cards in positions 1–3):** Pressing `K3` moves one B card to the right half (positions 4–6).  
   - *Example:* In step 3, `K3` was pressed on [B34, R24, B70, ...] (both B cards in left half). After the press, B70 moved to position 5 (right half).

2. **BOTH_RIGHT (Both B cards in positions 4–6):** Pressing `K3` moves both B cards to the left half (positions 1–3).  
   - *Example:* In step 4, `K3` was pressed on [B34, R24, B70, ...] (B70 in right half). After the press, B70 moved to position 3 (left half).

**Unresolved Cases:**
- **SPLIT (One B card in left, one in right):** The effect of `K3` varies.  
  - *Example 1:* Step 2: Split (B34 in left, B70 in right) → both moved to left half.  
  - *Example 2:* Step 5: Split (B34 in left, B70 in right) → both moved to right half.  
  - *Conclusion:* No consistent rule is established for split cases. The outcome depends on unobserved factors (e.g., card order, prior actions).

**Applicability:**  
These rules apply to the observed trajectory (H17). Unresolved split cases require further exploration.  

**Citations:**  
- Trajectory H17, steps 2–5.  
- Observations of queue transitions before and after `K3` presses.  

**Note:** This skill is provisional and may require refinement with additional data.
