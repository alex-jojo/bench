# Water-tank valve skill

Compare the specified valve’s assigned pair **before** opening it: V1 compares A to B, V2 compares B to C, and V3 compares C to D. Use **HIGH** if the left level is greater, **EQUAL** if they match, and **LOW** if the left level is smaller. Apply the matching change vector once, simultaneously in `[A, B, C, D]` order. Clamp negative results to zero; there is no upper cap. A valve can affect tanks outside its assigned pair.

## Change vectors and evidence

**V1 — A vs. B**
- **HIGH** `[+1, 0, +1, 0]` — H01 step 1: `[8,4,2,3] → [9,4,3,3]`.
- **EQUAL** `[0, +1, 0, 0]` — H02 step 1: `[8,8,7,2] → [8,9,7,2]`.
- **LOW** `[-1, +1, -1, 0]` — H06 step 5: `[3,4,5,5] → [2,5,4,5]`.

**V2 — B vs. C**
- **HIGH** `[0, +1, 0, +1]` — H01 step 2: `[9,4,3,3] → [9,5,3,4]`.
- **EQUAL** `[0, 0, +1, 0]` — H03 step 1: `[5,6,6,3] → [5,6,7,3]`.
- **LOW** `[0, -1, +1, -1]` — H02 step 5: `[11,9,10,2] → [11,8,11,1]`.

**V3 — C vs. D**
- **HIGH** `[+1, 0, +1, 0]` — H02 step 2: `[8,9,7,2] → [9,9,8,2]`.
- **EQUAL** `[0, 0, 0, +1]` — H04 step 2: `[9,5,10,10] → [9,5,10,11]`.
- **LOW** `[-1, 0, -1, +1]` — H04 step 3: `[9,5,10,11] → [8,5,9,12]`.

**Checks:** Reward reports whether the episode reached its goal, not whether individual transitions were valid. H03 and H04 both scored 0 but still provide evidence. H04 steps 2–3 show why the comparison must be made anew for each opening. A `0 → 0` observation alone allows either a decrement or no change: V2 HIGH leaves C at zero in H10 step 5, but leaves positive C unchanged in H01 step 2, establishing a zero change. All nine cases are uniquely determined.