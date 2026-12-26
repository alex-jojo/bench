---
name: state-prediction-q10-h19
description: |
  Skill: Key Rearrangement Rules for Q10
---

### Skill: Key Rearrangement Rules for Q10

**Supported Rules:**
- **K1 (G inspection):**
  - **BOTH_LEFT:** When both G cards are in positions 1-3, pressing K1 swaps them to positions 2 and 4 (e.g., step 7: G cards at 1 and 3 → moved to 2 and 4).
  - **SPLIT (e.g., positions 1 and 6):** Moves the left G card to position 3 (e.g., step 3: G83 at 1 → 3).
  - **SPLIT (e.g., positions 2 and 5):** No change (e.g., step 5: G cards at 2 and 5 → unchanged).

- **K2 (B inspection):**
  - **SPLIT (positions 3 and 5):** Moves B cards to positions 2 and 4 (e.g., step 2: B90 at 3 → 2, B95 at 5 → 4).
  - **SPLIT (positions 3 and 6):** No change (e.g., step 4: B cards at 3 and 6 → unchanged).

- **K3 (R inspection):**
  - **SPLIT (positions 3 and 6):** Moves the left R card to position 4 (e.g., step 1: R20 at 3 → 4), swaps G94 (pos 1) and G83 (pos 5).
  - **BOTH_RIGHT (positions 4 and 5):** No change (e.g., step 6: R cards at 4 and 5 → unchanged).

**Unresolved Cases:**
- K2's SPLIT behavior is inconsistent (e.g., step 2 vs. step 4). No rule can be generalized for all SPLIT cases.
- K1's SPLIT behavior depends on specific positions (e.g., step 3 vs. step 5). Further data is needed to confirm a consistent rule.

**Applicability:**
- Use the above rules for observed branches. Avoid assuming rules for untested cases (e.g., K2's SPLIT with other position pairs).  

**Trajectory Evidence:**
- **H19:** Confirmed K1 (BOTH_LEFT/SPLIT), K2 (SPLIT), K3 (SPLIT/BOTH_RIGHT) effects.  
- **Unresolved:** K2's SPLIT rule requires more data to disambiguate.
