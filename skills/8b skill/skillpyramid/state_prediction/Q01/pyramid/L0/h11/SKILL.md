---
name: state-prediction-q01-h11
description: |
  Skill: Card Rearrangement Rules for Key Presses
---

### Skill: Card Rearrangement Rules for Key Presses

**Supported Rules:**
1. **K1 (Red):**
   - **BOTH_LEFT/RIGHT:** Swap the two R cards.
   - **SPLIT:** Move the left R card to the front (position 1) and the right R card to the middle (position 3).
   - *Example:* In step 2, pressing K1 on split R cards (positions 2 and 5) resulted in R47 (originally at 5) moving to position 1 and R43 (originally at 2) moving to position 3.

2. **K2 (Blue):**
   - **SPLIT:** Swap the two B cards.
   - *Example:* In step 1, pressing K2 on split B cards (positions 3 and 6) swapped B90 and B3.

3. **K3 (Green):**
   - **SPLIT:** Move the right G card to the end (position 6).
   - *Example:* In step 4, pressing K3 on split G cards (positions 2 and 5) moved G65 (originally at 5) to position 6.

**Applicability:**
- These rules are derived from trajectory **H11** and apply to the observed cases. They are not guaranteed to work in all scenarios but are consistent with the provided data.

**Unresolved Cases:**
- **K3 (Green) in BOTH_LEFT/RIGHT:** No examples were observed to determine the rule for this case.
- **K2 (Blue) in BOTH_LEFT/RIGHT:** No examples were observed to determine the rule for this case.
- **K1 (Red) in BOTH_LEFT/RIGHT:** While swapping is observed in step 3, further validation is needed for consistency.

**Note:** This skill assumes the same rearrangement rules apply across all instances of the same key and case. Alternative explanations (e.g., different rules for other cases) remain possible but are not ruled out by the current evidence.
