<trajectory_skill id="H01">
## Q01 provisional skill: classify before pressing

Locate both cards of the key’s color (`K1` red, `K2` blue, `K3` green) in the **current** queue. Use `BOTH_LEFT` for positions 1–3, `BOTH_RIGHT` for positions 4–6, and `SPLIT` for one in each half. Recompute after every press.

**Observed in H01** (positions refer to the queue before each press):

- **Step 1 — `K2/SPLIT`:** `B7` and `B2` swapped positions 3 and 6; nothing else moved. Swapping the blue cards and swapping fixed slots 3 and 6 both fit.
- **Step 2 — `K1/SPLIT`:** `R8` moved from position 4 to the front, shifting positions 1–3 right by one. Both “move the right-half red card to the front” and “move slot 4 to the front” fit; merely swapping the reds does not.
- **Step 3 — `K2/BOTH_RIGHT`:** `B2` moved from position 4 to the front, shifting positions 1–3 right by one; `B7` stayed at 6. This could select the earlier blue card or fixed slot 4. The two `K2` observations rule out one fixed slot permutation across both cases.
- **Step 4 — `K3/BOTH_RIGHT`:** `G3` and `G6` swapped positions 4 and 5; nothing else moved. Swapping the green cards and swapping fixed slots 4 and 5 both fit.

Treat these as exact observations, not universal rules for new layouts. Untested: `K1/BOTH_LEFT`, `K1/BOTH_RIGHT`, `K2/BOTH_LEFT`, `K3/BOTH_LEFT`, and `K3/SPLIT`. None of the recorded presses was a no-op, but that does not rule out no-ops elsewhere; they still cost one action.

H01’s `K2 → K1 → K2 → K3` reached the recorded goal in 4 of 6 allowed presses (reward 1). That establishes success for this route, not that it was shortest.
</trajectory_skill>

<trajectory_skill id="H02">
## Q01 — Classify each press from the current queue

Before pressing a key, locate both cards of its inspection color: **K1 = red, K2 = blue, K3 = green**. Use `BOTH_LEFT` for positions 1–3, `BOTH_RIGHT` for positions 4–6, and `SPLIT` for one in each half. Reclassify after every press.

**Observed effects in H02** (positions refer to the queue immediately before the press):

- **Step 1 — K1 `BOTH_LEFT`:** R44 and R61 swapped positions 1 and 3. This fits swapping the red cards or reversing the left half; the observation does not distinguish them.
- **Step 2 — K3 `SPLIT`:** G61 and B12 swapped positions 5 and 6; G72 stayed at position 2. This rules out swapping the two greens on this input. A fixed 5↔6 swap and moving the right-half green to the back both fit.
- **Step 3 — K2 `BOTH_RIGHT`:** B79 moved from position 4 to the front; all other cards kept their relative order. Moving position 4 and moving the first blue both fit; moving both blues to the front does not.
- **Step 4 — K2 `SPLIT`:** B79 and B12 swapped positions 1 and 5. Swapping the blue cards and a fixed 1↔5 swap both fit.

These presses were not no-ops on the recorded inputs. The alternative rules are provisional on new queues, and five cases are untested: K1 `BOTH_RIGHT`/`SPLIT`, K2 `BOTH_LEFT`, and K3 `BOTH_LEFT`/`BOTH_RIGHT`.

H02 reached its exact target in **4 of 5 presses** for reward **1**. This confirms the recorded route, not that it was shortest. Every press costs one action, even if the queue stays unchanged.
</trajectory_skill>

<trajectory_skill id="H03">
## Q01 — Infer moves by key and color placement

Before each press, locate both cards of the inspected color: K1 = red, K2 = blue, K3 = green. Classify their positions as `BOTH_LEFT` (1–3), `BOTH_RIGHT` (4–6), or `SPLIT`. Recompute the case after each press and compare full card IDs, not just colors.

**Observed in H03.** Each bracket lists the input positions in their observed output order.

- **Step 1 — K3, `BOTH_LEFT`:** Greens at 1 and 2. `[2,3,4,5,6,1]`: G16 went from front to back, shifting the rest left.
- **Step 2 — K2, `SPLIT`:** Blues at 3 and 5. `[1,2,5,4,3,6]`: B59 and B33 swapped; all other cards stayed put.
- **Step 3 — K1, `SPLIT`:** Reds at 2 and 4. `[4,1,2,3,5,6]`: R35 moved from position 4 to the front.
- **Step 4 — K2, `BOTH_RIGHT`:** Blues at 4 and 5. `[4,1,2,3,5,6]`: B33 moved from position 4 to the front; B59 stayed at 5. This rules out both a no-op for this recorded case and a case-independent “K2 swaps the blues” rule.

Use these mappings as provisional predictions for matching cases. One observation per case cannot distinguish fixed-slot rules from color-relative rules that agree here—for example, swapping slots 3 and 5 versus swapping the two blues in K2 `SPLIT`. Untested: K1 `BOTH_LEFT` and `BOTH_RIGHT`; K2 `BOTH_LEFT`; K3 `SPLIT` and `BOTH_RIGHT`. Do not assume those presses are no-ops; even an unchanged queue costs one action.

H03 used all four presses without reaching the target (reward 0). That shows this route failed, not that its transitions were invalid or that another route could not succeed within budget.
</trajectory_skill>

<trajectory_skill id="H04">
## Provisional queue skill — Q01

Before each press, locate both cards of the key’s inspection color: **K1 red, K2 blue, K3 green**. Classify their positions as `BOTH_LEFT` (1–3), `BOTH_RIGHT` (4–6), or `SPLIT`. Recompute the case after each press and compare full card IDs, not just colors.

- **K1 `BOTH_LEFT` — H04 steps 2, 6:** Swapped the two reds, first in slots 2 and 3, then in slots 1 and 2. This supports a red-card swap rather than one fixed slot swap. Reds in slots 1 and 3 were not tested.
- **K1 `SPLIT` — H04 steps 4, 5:** Moved the right-hand red from slot 4 to the front, shifting slots 1–3 back and leaving slots 5–6 alone. The left-hand red was in slot 3, then slot 1. This rules out simply swapping the reds on those presses, but does not distinguish moving the right-hand red from moving slot 4 regardless of color.
- **K2 `BOTH_RIGHT` — H04 step 3:** With blues in slots 4 and 5, moved slot 4 to the front and preserved the other cards’ order. Moving the earlier blue and moving slot 4 both fit.
- **K2 `SPLIT` — H04 step 7:** Swapped the blues in slots 3 and 5, leaving everything else fixed. A blue-card swap and a fixed 3↔5 swap both fit.
- **K3 `BOTH_LEFT` — H04 step 1:** With greens in slots 1 and 2, moved the front card to the back and preserved the other cards’ order. A one-slot left rotation and moving the first green to the back both fit.
- **K3 `BOTH_RIGHT` — H04 step 8:** Swapped the greens in slots 4 and 6. Swapping the greens and reversing the right half both fit.

**Untested:** K1 `BOTH_RIGHT`, K2 `BOTH_LEFT`, and K3 `SPLIT`. Every recorded press changed the queue; this does not rule out no-ops elsewhere. Count every press against the budget, even if nothing moves. H04 used all eight presses without reaching the target, so reward 0 marks a failed route, not invalid transition evidence.
</trajectory_skill>

<trajectory_skill id="H05">
## Q01 provisional skill: classify before pressing

Before each press, locate both cards of the key’s inspected color: **K1 = red, K2 = blue, K3 = green**. Classify their positions as `BOTH_LEFT` (1–3), `BOTH_RIGHT` (4–6), or `SPLIT`. Reclassify on the new queue after every press.

In the mappings below, the numbers are **old positions in new front-to-back order**.

- **K2 / `SPLIT`** — H05 step 1: blues at 3 and 5; output `1,2,5,4,3,6`. Swapping slots 3 and 5 and swapping the two blue cards both explain this observation.
- **K1 / `BOTH_RIGHT`** — H05 step 2: reds at 4 and 6; output `1,2,3,5,6,4`. A left rotation of the back half and moving the earlier red to the back both fit.
- **K3 / `BOTH_LEFT`** — H05 step 3: greens at 1 and 2; output `2,3,4,5,6,1`. A full left rotation and moving the earlier green to the back both fit.
- **K2 / `BOTH_LEFT`** — H05 step 4: blues at 2 and 3; output `1,2,4,5,6,3`. Moving slot 3 to the back and moving the later blue to the back both fit.

Each observed case has only one example. The two K2 presses rule out one fixed position permutation for K2 across both cases, but do not distinguish fixed-slot from color-relative rules within either case. **Untested, not ruled out:** K1 `BOTH_LEFT` and `SPLIT`; K2 `BOTH_RIGHT`; K3 `BOTH_RIGHT` and `SPLIT`. Do not assume these are no-ops.

H05 reached its target on press 4 of 4 (reward 1), confirming that route, not that it was shortest. Count every press against the budget, even if the queue stays unchanged, and use before/after transitions as evidence even in failed attempts.
</trajectory_skill>

<trajectory_skill id="H06">
## Q01 provisional skill: classify before pressing

Before each press, locate the two cards inspected by the key: **K1 = red, K2 = blue, K3 = green**. Classify their positions in the current queue as `BOTH_LEFT` (1–3), `BOTH_RIGHT` (4–6), or `SPLIT` (one in each half). Recheck after every press.

- **K2 / `SPLIT` — H06 step 1:** B1 and B40 exchanged slots 2 and 4; all other cards stayed put. Swapping the two blues and swapping fixed slots 2 and 4 both fit this example.
- **K1 / `SPLIT` — H06 step 2:** R96 moved from slot 6 to the front, shifting slots 1–5 right. A right rotation and moving the right-half red to the front both fit. Simply swapping the two reds is ruled out here: R13 moved to slot 2, not slot 6.
- **K1 / `BOTH_LEFT` — H06 step 3:** R96 and R13 exchanged slots 1 and 2; all other cards stayed put. Swapping the reds and swapping fixed slots 1 and 2 both fit.
- **K3 / `BOTH_RIGHT` — H06 step 4:** G34 and G89 exchanged slots 4 and 6; all other cards stayed put. Swapping the greens, swapping fixed slots 4 and 6, and reversing the right half all fit.

Untested: K1 `BOTH_RIGHT`; K2 `BOTH_LEFT` and `BOTH_RIGHT`; K3 `BOTH_LEFT` and `SPLIT`. Don’t assume these cases do nothing or borrow a rule from another case. H06 reached its exact goal in 4 of 7 presses (reward 1); that confirms the recorded sequence, not a general rule for other layouts. An unchanged press still costs one action.
</trajectory_skill>

<trajectory_skill id="H07">
## Q01 provisional skill: classify before pressing

Before each press, locate both cards of the key’s inspection color: **K1 = red, K2 = blue, K3 = green**. Use `BOTH_LEFT` for positions 1–3, `BOTH_RIGHT` for positions 4–6, and `SPLIT` for one card in each half. Recompute the case after every press.

**Observed effects in H07** (positions refer to the queue before the press):

- **Step 1 — K2 `BOTH_LEFT`:** Blues at 2 and 3. Moved `B40` from 3 to the back, shifting positions 4–6 left. Moving position 3 and moving the later blue both explain this result.
- **Step 2 — K3 `SPLIT`:** Greens at 3 and 4. Moved `G89` from 4 to the back, shifting positions 5–6 left. Moving position 4 and moving the right-half green both fit.
- **Step 3 — K1 `SPLIT`:** Reds at 1 and 4. Moved `R96` from 4 to the front, shifting positions 1–3 right. Moving position 4 and moving the right-half red both fit.
- **Steps 4 and 6 — K3 `BOTH_RIGHT`:** Greens at 4 and 6. Swapped `G34` and `G89`, leaving all other cards in place. Both presses had the same green positions, so they do not distinguish swapping positions 4 and 6 from swapping the green cards.
- **Step 5 — K1 `BOTH_LEFT`:** Reds at 1 and 2. Swapped `R96` and `R13`, leaving all other cards in place. Swapping positions 1 and 2 and swapping the red cards both fit.

All six presses changed the queue, so a no-op is ruled out for those recorded inputs. **Untested:** K1 `BOTH_RIGHT`, K2 `SPLIT` and `BOTH_RIGHT`, and K3 `BOTH_LEFT`. Do not assume their effects or treat the observed positional patterns as proven for other card placements.

Plan against the exact card-ID order and count every press, even an unchanged one. H07 used all six presses and ended at `R13 R96 B1 G34 B40 G89`, not the target `R13 R96 B40 G89 B1 G34`. Reward 0 means this sequence missed the goal; it does not invalidate the observed transitions or show that no sequence could succeed.
</trajectory_skill>

<trajectory_skill id="H08">
## Q01 provisional skill: classify before each press

Locate both cards of the key’s inspection color (`K1` red, `K2` blue, `K3` green). Classify their **current** positions as `BOTH_LEFT` (1–3), `BOTH_RIGHT` (4–6), or `SPLIT` (one in each half). Compare exact card IDs, not just colors.

- **K1 / `SPLIT`:** Tentatively move the right-half red to the front, preserving the order of all other cards. In H08 step 1, `R82` moved from position 6 to the front; in step 3, `R45` moved from position 4 to the front. These two observations rule out a single fixed positional permutation for this case, including a full-queue right rotation. A right-half red at position 5 remains untested.
- **K3 / `BOTH_RIGHT`:** H08 step 2 swapped `G54` and `G84` at positions 5 and 6, leaving the rest unchanged. Swapping the greens and swapping the last two positions both fit; the observation does not distinguish them.
- **K2 / `SPLIT`:** H08 step 4 swapped `B4` and `B58` at positions 3 and 4, leaving the rest unchanged. Swapping the blues and swapping the middle two positions both fit; other split placements remain untested.

All other key/case combinations are unobserved; do not assume they are no-ops. H08’s `K1 → K3 → K1 → K2` reached its exact target on the fourth press for reward 1. That confirms the recorded route, not a general recipe. Every press costs one action, even if the queue stays unchanged.
</trajectory_skill>

<trajectory_skill id="H09">
## Q01 — Reclassify the queue before every press

K1 inspects red, K2 blue, and K3 green. Locate both cards of the inspected color in the **current** queue: `BOTH_LEFT` means both are in positions 1–3, `BOTH_RIGHT` means both are in 4–6, and `SPLIT` means one is in each half.

**Observed rearrangements (H09).** The numbers below are old positions listed in their new front-to-back order.

- **K1 `BOTH_RIGHT`** — Steps 2–3: red at (4,5), then (4,6); both presses gave `1 2 3 5 6 4`, rotating the right half left by one.
- **K1 `SPLIT`** — Step 7: red at (3,4); `4 1 2 3 5 6`, bringing position 4 to the front.
- **K2 `BOTH_LEFT`** — Step 4: blue at (2,3); `1 2 4 5 6 3`, sending position 3 to the back.
- **K2 `SPLIT`** — Step 5: blue at (2,6); `1 6 3 4 5 2`, swapping positions 2 and 6.
- **K3 `BOTH_LEFT`** — Step 6: green at (1,3); `2 3 4 5 6 1`, sending position 1 to the back.
- **K3 `SPLIT`** — Step 1: green at (1,5); `1 2 3 4 6 5`, swapping positions 5 and 6.

Use these as provisional positional rules. For example, K2 `SPLIT` rules out a no-op on the recorded queue, but does not distinguish swapping fixed positions 2 and 6 from swapping the two blue cards. K1 `BOTH_LEFT`, K2 `BOTH_RIGHT`, and K3 `BOTH_RIGHT` are untested; a no-op is still possible in those cases and would cost a press.

H09 reached the exact target on press 7 of 7 (reward 1). That confirms the recorded path, not that it was shortest.
</trajectory_skill>

<trajectory_skill id="H10">
## Q01 provisional skill: classify before pressing

Use the current queue to locate both cards of the key’s inspection color: **K1 → red, K2 → blue, K3 → green**. Classify their positions as `BOTH_LEFT` (1–3), `BOTH_RIGHT` (4–6), or `SPLIT`. Recompute the case after every press.

**Observed transitions in H10** (positions refer to the queue before the press):

- **K1 / `SPLIT`** — reds at 1 and 4: move card 4 to the front, shifting cards 1–3 right (step 2).
- **K1 / `BOTH_LEFT`** — reds at 2 and 3: swap positions 2 and 3 (step 5).
- **K2 / `SPLIT`** — blues at 3 and 6: swap positions 3 and 6 (step 1).
- **K2 / `BOTH_RIGHT`** — blues at 4 and 6: move card 4 to the front, shifting cards 1–3 right (step 3).
- **K3 / `BOTH_RIGHT`** — greens at 4 and 5: swap positions 4 and 5 in both starting orders (steps 4 and 6).

Use these as provisional predictions for the corresponding key and case. Where the two inspected cards swapped, the evidence does not distinguish a fixed-position swap from a swap that follows the color pair when it occupies other slots. By contrast, K1 `SPLIT` and K2 `BOTH_RIGHT` moved other cards too, ruling out a swap of only the inspected pair in those observations. **Untested:** K1 `BOTH_RIGHT`, K2 `BOTH_LEFT`, and K3 `BOTH_LEFT` or `SPLIT`; do not assume they are no-ops.

After H10 step 5, only the blue cards were out of place relative to the goal. Step 6 swapped the greens instead. Reward 0 means the six-press attempt missed the target, not that its transitions were invalid. Check the exact card order against the goal and count every press, even one that leaves the queue unchanged.
</trajectory_skill>

<trajectory_skill id="H11">
## Q01 — Classify before pressing

Before each press, locate both cards of the key’s inspection color: **K1 = red, K2 = blue, K3 = green**. Classify the current queue as `BOTH_LEFT` (slots 1–3), `BOTH_RIGHT` (slots 4–6), or `SPLIT` (one in each half). Reclassify after every press.

- **K2 / `SPLIT` — H11 step 1:** Swapped slots 3 and 6, leaving the rest unchanged. Those slots held the two blue cards, so this does not distinguish swapping fixed slots from swapping the blue pair.
- **K1 / `SPLIT` — H11 step 2:** Moved slot 5 to the front, shifting old slots 1–4 right and leaving slot 6 alone. Slot 5 held the right-half red card. Moving slot 5 and moving the right-half red are both consistent; simply swapping the reds is not.
- **K1 / `BOTH_LEFT` — H11 steps 3 and 5:** Swapped slots 1 and 3 and left all other slots unchanged. The reds occupied those same slots both times, so the repeat does not distinguish a fixed-slot swap from swapping the reds.
- **K3 / `SPLIT` — H11 step 4:** Swapped slots 5 and 6 (G65 and B90), leaving G42 in slot 2. Swapping the last two slots and moving the right-half green to the back both fit; swapping the two greens does not.

All other key/case combinations are **untested**, not ruled out or known to be no-ops. An unchanged press would still cost one action. H11’s reward of 0 means the goal was not reached in five presses; it does not invalidate the observed transitions or establish that the goal was unreachable.
</trajectory_skill>

<trajectory_skill id="H12">
## Q01 skill: Classify before pressing

Before each press, locate both cards of the color inspected by the key: **K1 = red, K2 = blue, K3 = green**. Classify their positions as `BOTH_LEFT` (1–3), `BOTH_RIGHT` (4–6), or `SPLIT`. Recompute after every press using the new queue.

**Observed in H12**, in press order. The position lists give the old positions in their new front-to-back order.

- **K3 `BOTH_RIGHT`**: G37 and G8 at 4 and 5 exchanged places (`1,2,3,5,4,6`). This could be a swap of the green cards or a swap of slots 4 and 5.
- **K1 `SPLIT`**: R28 moved from 6 to the front, shifting the other cards back (`6,1,2,3,4,5`). A one-slot right rotation and a move of the rightmost red card to the front both fit.
- **K2 `BOTH_LEFT`**: With blue cards at 2 and 3, B89 moved from 3 to the back, preserving the order of the other cards (`1,2,4,5,6,3`). This could select slot 3 or the rightmost blue card.
- **K2 `SPLIT`**: B65 and B89 at 2 and 6 exchanged places (`1,6,3,4,5,2`). This could select the blue cards or slots 2 and 6.

The two K2 observations rule out one fixed positional permutation for both recorded cases. None of the four presses was a no-op, but that does not rule out no-ops in untested conditions; they still cost one action. **Untested:** K1 `BOTH_LEFT` and `BOTH_RIGHT`, K2 `BOTH_RIGHT`, and K3 `BOTH_LEFT` and `SPLIT`. For observed cases with different card positions, keep the positional and color-relative explanations provisional.

H12 reached the exact target on press 4 of 5 and earned reward 1. That confirms the recorded sequence worked, not that it was shortest or that any candidate rule is universal.
</trajectory_skill>

<trajectory_skill id="H13">
## Q01 provisional skill: classify before each press

Inspect red for **K1**, blue for **K2**, and green for **K3**. In the current queue, classify the two inspected cards as `BOTH_LEFT` (positions 1–3), `BOTH_RIGHT` (4–6), or `SPLIT` (one in each half). Reclassify after every press, even when repeating the same key.

**Observed transitions in H13** (`move to back` preserves the order of the other cards):

- **Step 1 — K3, `BOTH_LEFT` (1, 2):** moved G9 from position 1 to the back.
- **Step 2 — K1, `BOTH_RIGHT` (4, 5):** moved R41 from position 4 to the back.
- **Step 3 — K2, `BOTH_LEFT` (2, 3):** moved B16 from position 3 to the back.
- **Step 4 — K2, `SPLIT` (2, 6):** exchanged B56 and B16; the other positions stayed fixed.
- **Step 5 — K3, `SPLIT` (1, 4):** moved G9 from position 4 to the back, leaving G5 at the front.

Use these as provisional patterns, not universal rules. For example, K3 step 5 rules out “K3 always moves the front card,” but it does not tell whether this `SPLIT` rule selects position 4 or the green card in the right half. **Untested:** K1 `BOTH_LEFT` and `SPLIT`, K2 `BOTH_RIGHT`, and K3 `BOTH_RIGHT`. No press in H13 was unchanged; that does not rule out no-ops elsewhere, and they still cost an action.

H13 used all five presses without reaching the target (reward 0). The failed route still provides evidence for each transition.
</trajectory_skill>

<trajectory_skill id="H14">
## Q01 skill: Classify the current queue before each press

K1 inspects red, K2 blue, and K3 green. Locate both cards of that color in the **current** queue: positions 1–3 are left and 4–6 are right. H14 tested only `SPLIT`; `BOTH_LEFT` and `BOTH_RIGHT` are untested for all three keys.

- **K1 / `SPLIT` (H14 steps 3 and 5):** Moved the card in position 4 to the front, shifted positions 1–3 one place right, and left positions 5–6 unchanged. The moved card was the right-hand red both times (`R92`, then `R91`). This rules out merely swapping the reds in those states, but does not distinguish “move position 4” from “move the right-hand red.”
- **K2 / `SPLIT` (H14 steps 2 and 4):** Swapped `B38` and `B67`, leaving all other cards in place. The swaps were positions 2↔5 and 3↔5, ruling out one fixed slot permutation for both observations. Swapping the two blues fits, but so does swapping the left-hand blue with position 5: the right-hand blue was in position 5 both times.
- **K3 / `SPLIT` (H14 step 1):** Moved `G43` from position 4 to the back, shifted positions 5–6 one place left, and left positions 1–3 unchanged. This was not a swap of the greens. Both “rotate the right half left” and “move the right-hand green to the back” fit this one observation.

H14 used all five presses and earned 0: the final queue had `B38` and `B67` in the opposite order from the goal. That failure does not invalidate the recorded transitions. Compare exact card IDs against the goal after each press, and count even an unchanged press against the budget.
</trajectory_skill>

<trajectory_skill id="H15">
## Q01 skill: classify before pressing

Locate both cards of the key’s inspection color (`K1` red, `K2` blue, `K3` green) in the **current** queue. Classify them as `BOTH_LEFT` (positions 1–3), `BOTH_RIGHT` (4–6), or `SPLIT`. Recompute after every press, and compare exact card IDs, not just colors.

- **`K1 / BOTH_RIGHT` — H15 press 1:** Reds were at 4 and 6. The last three cards changed from `R45 G84 R82` to `G84 R82 R45`; the first three stayed put. Rotating the right half left and moving the first red to the back both fit this example.
- **`K2 / BOTH_LEFT` — H15 press 3:** Blues were at 1 and 2. `B58` moved from position 2 to the back, preserving the order of the other cards. This does not distinguish moving position 2 from moving the second blue.
- **`K2 / SPLIT` — H15 press 4:** Only `B4` and `B58` exchanged places. They occupied positions 1 and 6, so swapping the blues and swapping the endpoints both fit.
- **`K3 / SPLIT` — H15 presses 2 and 5:** `G84`, the right-half green, moved from position 4 and then from position 5 to the back, preserving the order of every other card each time. Moving the right-half green to the back is a working hypothesis. The two presses **rule out one fixed position permutation** for this case, but do not establish what happens when the right-half green is already last.

**Untested cases:** `K1 / BOTH_LEFT`, `K1 / SPLIT`, `K2 / BOTH_RIGHT`, and `K3` with both greens in either half. No recorded press was a no-op; that does not rule out no-ops elsewhere. Count every press against the budget, even if nothing moves. H15 used all five presses without reaching the exact goal (`B58` was still at the front instead of `B4`), so reward 0 marks failure of the route, not invalidity of its individual transitions.
</trajectory_skill>

<trajectory_skill id="H16">
## Q01 provisional skill: classify the queue before each press

Inspect both cards of the key’s color: **K1 red, K2 blue, K3 green**. Positions 1–3 are left and 4–6 are right. Classify the current queue as `BOTH_LEFT`, `BOTH_RIGHT`, or `SPLIT` before predicting the next queue.

- **K1 · SPLIT:** In **H16 steps 2 and 4**, the card at position 4 moved to the front, preserving the order of the other five. This supports moving position 4 to the front, but moving the right-half red to the front also fits: it was at position 4 both times. Step 2 rules out simply swapping the reds or bringing both reds to the front.
- **K1 · BOTH_LEFT:** In **H16 step 5**, only positions 1 and 2 exchanged cards, swapping the two reds. Swapping the reds and swapping those fixed slots both fit; other left-half red placements were not tested.
- **K2 · SPLIT:** In **H16 steps 3 and 6**, only the blues exchanged places, at positions 2 and 5, then 3 and 5. This supports swapping the blues and rules out a single fixed pair of slots. The right-half blue was at position 5 both times, so a rule that specifically uses slot 5 remains possible.
- **K3 · BOTH_LEFT:** In **H16 step 1**, the front card, G67, moved to the back and all others kept their order. A one-place left rotation and moving the earlier green to the back both fit this observation.

**Untested:** K1 `BOTH_RIGHT`; K2 `BOTH_LEFT` and `BOTH_RIGHT`; K3 `SPLIT` and `BOTH_RIGHT`. Don’t assume these are no-ops. No unchanged press was recorded, and even an unchanged press costs one action. H16 reached its exact target in six of eight allowed presses (reward 1); that confirms the recorded route, not the untested rules.
</trajectory_skill>

<trajectory_skill id="H17">
## Q01 skill: Classify the queue before each press

Find both cards of the key’s inspection color (K1 red, K2 blue, K3 green). Use `BOTH_LEFT` for positions 1–3, `BOTH_RIGHT` for positions 4–6, and `SPLIT` for one card in each half. Recompute the case after every press. Each press costs one action, even if the queue is unchanged.

**Observed rules.** The lists below give the old positions in their new front-to-back order.

- **K1 / `SPLIT`** — H17 step 1: reds at 1 and 4; `4,1,2,3,5,6` moved `R61` to the front.
- **K2 / `BOTH_RIGHT`** — H17 step 2: blues at 4 and 6; `4,1,2,3,5,6` moved `B79` to the front.
- **K2 / `SPLIT`** — H17 step 3: blues at 1 and 6; `6,2,3,4,5,1` swapped `B79` and `B12`.
- **K3 / `BOTH_RIGHT`** — H17 step 4: greens at 4 and 5; `1,2,3,5,4,6` swapped `G72` and `G61`.

Use these position lists as provisional predictions. The observations rule out a no-op on the four recorded inputs, but do not distinguish fixed-position rules from color-relative rules that agree there. For example, K2’s split press could swap the endpoints or swap the inspected cards; those were the same pair in H17. Untested: K1 `BOTH_LEFT` and `BOTH_RIGHT`; K2 `BOTH_LEFT`; K3 `BOTH_LEFT` and `SPLIT`.

**Outcome.** H17 step 3 matched the goal except for the reversed red pair. Step 4 left that pair unchanged and reversed the greens. Reward 0 means this four-press attempt missed the goal, not that its individual transitions are invalid or that another four-press route is impossible.
</trajectory_skill>

<trajectory_skill id="H18">
## Q01 skill: Classify the key before pressing

Recompute the case from the current queue: **K1 inspects red, K2 blue, K3 green**. Positions 1–3 are left and 4–6 are right. Use `BOTH_LEFT`, `BOTH_RIGHT`, or `SPLIT` according to where the two inspected cards are.

- **K1 / `BOTH_RIGHT` — H18 step 2:** With reds at 4 and 5, `R66` moved from 4 to the back, shifting positions 5–6 left. Both “rotate the right half left” and “move the first red to the back” fit.
- **K2 / `BOTH_LEFT` — H18 step 3:** With blues at 1 and 2, `B89` moved from 2 to the back, preserving the other cards’ order. Both “move slot 2” and “move the later blue” fit.
- **K2 / `SPLIT` — H18 step 4:** The blues at 1 and 6 swapped; nothing else moved. Swapping the blues and swapping the endpoints are indistinguishable here.
- **K3 / `SPLIT` — H18 steps 1 and 5:** With greens at (3,5) and (2,4), respectively, `G8` moved from 5 and then from 4 to the back, preserving the other cards’ order each time. “Move the right-half green to the back” fits both, but other placements are untested. A fixed positional permutation for this case is ruled out: step 1 swapped the last two slots; step 5 rotated the last three.

**Untested:** K1 `BOTH_LEFT` and `SPLIT`; K2 `BOTH_RIGHT`; K3 `BOTH_LEFT` and `BOTH_RIGHT`. Don’t assume these cases are no-ops; even a no-op costs a press. H18 used all five presses without reaching the target (reward 0), but its recorded transitions still establish the effects above for those inputs.
</trajectory_skill>

<trajectory_skill id="H19">
## Q01 — Classify before each press

Use `K1 → R`, `K2 → B`, `K3 → G`. Locate both cards of the inspected color in the **current** queue: positions 1–3 are left, 4–6 are right. Classify the pair as `BOTH_LEFT`, `BOTH_RIGHT`, or `SPLIT`, then compare ordered card IDs before and after the press.

**Observed transitions (H19).** The tuples list the old positions in their new order. They describe exactly what happened; the positional and color-relative explanations are both provisional.

- **Step 1, K1 `BOTH_RIGHT`** (reds at 4, 6): `(1,2,3,5,6,4)` — rotate the right half left, or move the first red to the back.
- **Step 2, K3 `BOTH_LEFT`** (greens at 1, 2): `(2,3,4,5,6,1)` — rotate the whole queue left, or move the first green to the back.
- **Step 3, K2 `BOTH_LEFT`** (blues at 2, 3): `(1,2,4,5,6,3)` — move position 3 to the back, or move the second blue to the back.
- **Step 4, K3 `SPLIT`** (greens at 1, 5): `(1,2,3,4,6,5)` — swap the last two positions, or move the right-hand green to the back.
- **Step 5, K1 `SPLIT`** (reds at 3, 4): `(4,1,2,3,5,6)` — move position 4 to the front, or move the right-hand red to the front.
- **Step 6, K2 `SPLIT`** (blues at 3, 5): `(1,2,5,4,3,6)` — swap positions 3 and 5, or swap the two blues.

Each listed case has one example. None of these six presses was a no-op, and each key produced different position permutations in its two recorded cases, ruling out one fixed position permutation per key across cases. `K1 BOTH_LEFT`, `K2 BOTH_RIGHT`, and `K3 BOTH_RIGHT` are untested, not ruled out.

H19 reached its recorded goal in 6 of 8 allowed presses (reward 1), which confirms the recorded route, not its optimality. Count every press, even if the queue stays unchanged; a failed route can still provide valid transition evidence.
</trajectory_skill>

<trajectory_skill id="H20">
## Q01 skill: Classify before pressing

Inspect **red for K1, blue for K2, and green for K3**. Recompute the case from the current queue before every press: `BOTH_LEFT` means both cards are in slots 1–3, `BOTH_RIGHT` means both are in slots 4–6, and `SPLIT` means one is in each half.

**Observed effects in H20** (slots refer to the queue before the press):

- **K2 / BOTH_RIGHT (step 1):** Blues were in slots 4 and 6. `B90` moved from slot 4 to the front; `B3` stayed last. This rules out moving the later blue to the front in this state, but moving the earlier blue and moving slot 4 both fit.
- **K3 / SPLIT (step 2):** Greens were in slots 2 and 4. `G65` moved from slot 4 to the back, preserving the order of the other cards. Moving the right-half green and moving slot 4 both fit.
- **K1 / SPLIT (steps 3–4):** First `R47`, then `R43`, moved from slot 4 to the front, preserving the order of the other cards. The left red was in slot 3, then slot 1. Both presses fit moving the right-half red or moving slot 4; neither was a simple red-card swap.
- **K1 / BOTH_LEFT (step 5):** `R43` and `R47` swapped slots 1 and 2; nothing else moved. Swapping the red pair and swapping those fixed slots both fit.
- **K3 / BOTH_RIGHT (step 6):** `G42` and `G65` swapped slots 4 and 6; slot 5 stayed fixed. Swapping the green pair and reversing the right half both fit.

**Untested:** K1 / `BOTH_RIGHT`, K2 / `BOTH_LEFT` or `SPLIT`, and K3 / `BOTH_LEFT`. The observed cases do not distinguish the alternatives above at other card placements.

H20 reached the exact goal on press 6 of 8 and earned reward 1. Use before/after card order to infer each press’s effect, even in failed attempts. An unchanged queue still costs one press.
</trajectory_skill>