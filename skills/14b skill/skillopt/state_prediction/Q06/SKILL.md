

**Queue Rearrangement Rules**

**K1 (G)**
- BOTH_LEFT: next_state = [1,3,4,5,6,2] (positions 1,3,4,5,6,2 of original)
- SPLIT: next_state = [1,2,3,6,5,4] (positions 1,2,3,6,5,4) [swap positions 4 and 6]
- *Note: Inconsistent behavior observed in step6 of H02 may indicate additional conditions.*

**K2 (B)**
- BOTH_LEFT: next_state = [4,1,2,3,5,6] (positions 4,1,2,3,5,6)
- BOTH_RIGHT: next_state = [1,2,3,4,5,6] (no change)
- SPLIT: next_state = [2,3,4,5,6,1] (positions 2,3,4,5,6,1) [observed variation: move left B to 3 and right B to 6 in H16 step 1]

**K3 (R)**
- BOTH_LEFT: next_state = [5,2,3,4,1,6] (positions 5,2,3,4,1,6)
- SPLIT: next_state = [6,1,2,3,4,5] (positions 6,1,2,3,4,5) [move left R to 2 and right R to 6 as observed in H14 step 3]
- BOTH_RIGHT: next_state = [1,2,3,5,6,4] (positions 1,2,3,5,6,4)

**Constraints**
- A press must change the queue state to avoid wasting actions. If no valid rearrangement exists for the current branch, the action is invalid.
