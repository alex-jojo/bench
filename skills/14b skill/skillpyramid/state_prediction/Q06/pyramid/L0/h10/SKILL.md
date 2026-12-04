---
name: state-prediction-q06-h10
description: |
  Provisional Skill for Instance Q06
---

### Provisional Skill for Instance Q06

**Key Rules Observed:**
1. **K1 (G):**
   - **BOTH_LEFT**: When both G cards are in positions 1–3, pressing K1 moves the second G to position 2 and shifts the rest of the queue to the right (e.g., H10 step 1: `["G89","B84","G10",...]` → `["G89","G10",...]`).
   - **SPLIT/RIGHT**: Not observed in this trajectory; behavior remains unresolved.

2. **K2 (B):**
   - **BOTH_RIGHT**: When both B cards are in positions 4–6, pressing K2 swaps them to positions 2 and 4 (H10 step 2: `["G89","G10","R69","B10",...]` → `["G89","B84","R69","B10",...]`).
   - **BOTH_LEFT**: When both B cards are in positions 1–3, pressing K2 swaps the first two cards with the B cards (H10 step 5: `["G10","B84","B10",...]` → `["R1","G10","B84",...]`).

3. **K3 (R):**
   - **SPLIT**: When R cards are split (e.g., positions 3 and 5), pressing K3 moves them to the right half (H10 step 3: `["G89","B84","R69","B10","R1",...]` → `["G10","G89","B84","R69","B10","R1"]`).
   - **BOTH_RIGHT**: When both R cards are in positions 4–6, pressing K3 swaps them to positions 5 and 6 (H10 step 4: `["G10","G89","B84","R69","B10","R1"]` → `["G10","G89","B84","B10","R1","R69"]`).

**Unresolved Cases:**
- **K1 (G)**: Behavior for **SPLIT** or **BOTH_RIGHT** cases is untested in this trajectory.
- **K2 (B)**: Behavior for **SPLIT** cases is untested.
- **K3 (R)**: Behavior for **BOTH_LEFT** cases is untested.

**Applicability:**
- The rules above apply to the observed cases in trajectory **H10**. Other scenarios (e.g., K1 with split G cards) require further testing.
