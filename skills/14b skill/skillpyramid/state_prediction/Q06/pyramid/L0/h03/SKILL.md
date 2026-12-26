---
name: state-prediction-q06-h03
description: |
  Skill: Key Press Rearrangement Rules for Q06
---

### Skill: Key Press Rearrangement Rules for Q06

**Supported Rules:**
- **K1 (G):**
  - **BOTH_RIGHT**: Swap positions 1 and 3 in the left half (e.g., `["B27","R80","B86",...]` → `["B86","B27","R80",...]` in trajectory H03).
  - **SPLIT**: Swap positions 4 and 6 in the right half (e.g., `["R80","R53","G84",...]` → `["G84","R53","R80",...]` in H03).

- **K3 (R):**
  - **SPLIT**: Move the last element to the front (swap positions 1 and 6, e.g., `["B86","B27","R80","R53","G84","G94"]` → `["G94","B86","B27","R80","R53","G84"]` in H03).
  - **BOTH_RIGHT**: Move the first element of the right half to its end (e.g., `["G84","R53","R80"]` → `["R53","R80","G84"]` in H03).

- **K2 (B):**
  - **BOTH_LEFT**: Swap positions 1 and 4 (e.g., `["G94","B86","B27","R53",...]` → `["R53","G94","B86","B27",...]` in H03).

**Applicability:**
- Rules apply based on the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) determined by the positions of the inspected color's cards.
- Trajectory H03 confirms these rules for the observed branches.

**Unresolved Cases:**
- No evidence for other branches (e.g., K1/BOTH_LEFT, K2/SPLIT, K3/BOTH_LEFT) in this instance. These cases remain untested.
