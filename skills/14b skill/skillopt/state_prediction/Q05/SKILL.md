

**Rearrangement Rules**

### Key-Case Permutations
| Key | Case     | Source Positions (1-6) |
|-----|----------|-----------------------|
| K1  | SPLIT    | [2,3,4,5,6,1]        |
| K2  | SPLIT    | [1,5,3,4,2,6]        |
| K2  | BOTH_RIGHT | [1,4,3,2,5,6]       |
| K3  | SPLIT    | [5,1,2,3,4,6]        |
| K3  | BOTH_LEFT | [1,3,4,5,6,2]        |
| K3  | BOTH_RIGHT | [4,2,3,1,5,6]       |

**State Transition Constraints**
1. **Case Determination**: Before each press, identify both cards of the key's color and classify as:
   - **BOTH_LEFT**: Both cards in positions 1-3.
   - **BOTH_RIGHT**: Both cards in positions 4-6.
   - **SPLIT**: One card in each half.
2. **Rearrangement Dependency**: The same key-case pair must use the exact permutation rule from the table. Inconsistent outcomes (e.g., K2 SPLIT in H08 steps 1 vs 4) invalidate the action.

**Rejection Rules**
- **Invalid Case**: If a key's color cards don't form BOTH_LEFT, BOTH_RIGHT, or SPLIT, the action is rejected.
- **Inconsistent Rearrangement**: If the same key-case pair produces different permutations across steps (e.g., K2 SPLIT), the action is rejected.

**Key-Specific Rules**
- **K1 (B)**:
  - **BOTH_LEFT**: When both B cards are in positions 1-3, move the second B card to position 5 ([1,2,5,4,3,6]).
  - **SPLIT**: When B cards are in positions 3 and 6, move to 2 and 5 ([2,3,4,5,6,1]). If in positions 2 and 5, move to 1 and 4 ([5,1,2,3,4,6]).
- **K2 (R)**:
  - **BOTH_LEFT**: Apply [6,1,2,3,4,5].
  - **BOTH_RIGHT**: Apply [1,4,3,2,5,6].
  - **SPLIT**: When R cards are in positions 2 and 5, swap them ([1,5,3,4,2,6]).
- **K3 (G)**:
  - **BOTH_LEFT**: Apply [1,3,4,5,6,2].
  - **BOTH_RIGHT**: Apply [4,2,3,1,5,6].
  - **SPLIT**: Apply [5,1,2,3,4,6].
