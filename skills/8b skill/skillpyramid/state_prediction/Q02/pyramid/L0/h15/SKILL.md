---
name: state-prediction-q02-h15
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Supported Rules:**
1. **Key K1 (B):**
   - **Case: BOTH_LEFT** (both B cards in positions 1–3): Swap positions **2 and 5**.
     - *Example:* In step 3, pressing K1 when B cards were at positions 1 and 3 swapped positions 2 and 5, progressing toward the goal.
   - **Untested:** Behavior for other cases (e.g., BOTH_RIGHT or SPLIT).

2. **Key K2 (G):**
   - **Case: SPLIT** (one G card in each half): Swap positions **3 and 6**.
     - *Example:* In step 2, pressing K2 when G cards were split swapped positions 3 and 6, rearranging the queue.
   - **Untested:** Behavior for other cases (e.g., BOTH_LEFT or BOTH_RIGHT).

3. **Key K3 (R):**
   - **Case: SPLIT** (one R card in each half): Rotate the **right half (positions 4–6)** left once.
     - *Example:* In step 1, pressing K3 when R cards were split rotated the right half left, moving R93 to position 5.
   - **Untested:** Behavior for other cases (e.g., BOTH_LEFT or BOTH_RIGHT).

**Unresolved Cases:**
- **K3 in SPLIT:** Step 4 showed no change when pressing K3 in SPLIT, suggesting possible exceptions or additional conditions (e.g., card identities or specific configurations).
- **Other Cases:** Rules for BOTH_LEFT/BOTH_RIGHT for all keys and SPLIT for other keys remain untested.

**Evidence:**
- The trajectory successfully reached the goal using these rules, confirming their validity in tested scenarios.
- Step 4’s inaction for K3 in SPLIT highlights a potential edge case or untested rule variation.

**Caveats:**
- Rules apply only to the tested cases; untested scenarios may behave differently. For example, K3 in SPLIT might require additional checks (e.g., card IDs) to determine action.
