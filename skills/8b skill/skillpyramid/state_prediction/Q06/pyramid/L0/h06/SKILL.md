---
name: state-prediction-q06-h06
description: |
  Skill: Rearrangement Rules for Keys Based on Color and Position Cases
---

### Skill: Rearrangement Rules for Keys Based on Color and Position Cases

**Key Rules and Applicability:**

1. **K3 (Red, R):**
   - **BOTH_LEFT**: Move the two R cards to the right half (positions 4–6). If already in the left half, no change.
   - **SPLIT**: Move the left R card to position 1 and the right R card to position 4.
   - **BOTH_RIGHT**: No change (no observed effect in trajectory).

2. **K2 (Blue, B):**
   - **BOTH_LEFT**: Move each B card one position to the right.
   - **BOTH_RIGHT**: Move each B card one position to the left.
   - **SPLIT**: Move each B card one position to the left.

3. **K1 (Green, G):**
   - **SPLIT**: Swap the cards in positions 4 and 6.
   - **BOTH_LEFT**/**BOTH_RIGHT**: No observed cases in trajectory; assume no effect unless further evidence.

**Unresolved Cases:**
- **K3 (BOTH_LEFT)**: The rule for both left cards is inferred from the absence of change in step 1, but this may not apply universally.
- **K1 (BOTH_LEFT/**BOTH_RIGHT)**: No data to confirm rules for these cases.

**Evidence from Trajectory:**
- **K2 (BOTH_LEFT)** in step 7: B cards moved from positions 2–3 to 3–4 (right shift).
- **K2 (BOTH_RIGHT)** in step 2: B cards moved from 5–6 to 2–5 (left shift).
- **K3 (SPLIT)** in step 3: R cards moved from 3–6 to 1–4.
- **K1 (SPLIT)** in step 4: Positions 4 and 6 swapped.

**Note:** The rules are derived from observed effects in the trajectory. Untested cases (e.g., K3 BOTH_LEFT, K1 BOTH_LEFT/**BOTH_RIGHT) remain unresolved and require further validation.
