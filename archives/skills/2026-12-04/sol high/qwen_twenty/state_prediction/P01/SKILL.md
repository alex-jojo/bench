<trajectory_skill id="H01">
# P01 — Provisional click rules

Read and return the board in `ABCDEFGHI` order, left to right and top to bottom. Look up the clicked glyph and its **pre-click** bit. Apply the matching rule to a copy of the original board, simultaneously; skip off-board neighbors, leave unlisted cells unchanged, and do not trigger more clicks. Treat the rules below as predictions where the evidence is incomplete.

## g1 — A, H, I
- **Clicked 0:** Predict changing only the clicked cell to `1`. H01 step 1, H: `111100001 → 111100011`. No in-bounds neighbor changed on this board; any effect below H was clipped and remains untested.
- **Clicked 1:** Predict changing only the clicked cell to `0`. H01 step 2, A: `111100011 → 011100011`. No in-bounds neighbor changed on this board; effects above or left of A remain untested. Neither step rules out neighbor effects on other starting patterns.

## g2 — E, F, G
- **Clicked 0:** Predict changing only the clicked cell to `1`. H01 step 3, E: `011100011 → 011110011`. All eight neighbors were in bounds and stayed unchanged, ruling out an unconditional flip of any neighbor for this branch. Conditional changes or writes that matched existing bits could still fit.
- **Clicked 1:** Untested. Do not assume it mirrors the `0` branch.

## g3 — B, C, D
- **Clicked 1:** Predict changing the clicked cell to `0` and flipping its immediate left neighbor if present. H01 step 4, D: `011110011 → 011010011` (only D changed; no left neighbor). Step 5, B: `011010011 → 101010011` (B became `0` and its left neighbor A became `1`). Step 5 rules out a self-only rule. Setting the left neighbor to `1` also fits: no click tested a left neighbor already at `1`.
- **Clicked 0:** Untested. Do not assume the same neighbor effect.

H01 earned terminal reward `1` because its final board matched the goal after five clicks. There was no intermediate reward; the before/after boards are the evidence for each transition.
</trajectory_skill>

<trajectory_skill id="H02">
# P01 — Provisional click-transition skill

Read and return the board in `ABCDEFGHI` order, left to right and top to bottom. Look up the clicked glyph and branch on the clicked cell’s **original** bit. Apply any changes simultaneously from the original board, clip off-board targets, and leave all other cells unchanged. Do not trigger further clicks. The goal and click budget do not affect the transition.

The simplest prediction for each observed glyph/bit pair is to flip only the clicked cell. This fits all seven complete before/after comparisons in `H02`, but an unchanged neighbor could have been assigned the value it already held.

## g1 — A, H, I

**Apply provisionally:** Flip the clicked cell for either starting bit.

- `H02` step 1: H started at `1`: `001110011 → 001110001`. Only H changed.
- Step 2: A started at `0`: `001110001 → 101110001`. Only A changed.
- Step 6: A started at `1`: `111011001 → 011011001`. Only A changed.

For the `1` branch, both observed right neighbors were `1` and stayed `1`. That rules out an unconditional right-neighbor flip, but not setting the right neighbor to `1`. For the `0` branch, the only example is at A, where north and west are clipped.

## g2 — E, F, G

**Apply provisionally:** For a starting `0`, flip the clicked cell only. For a starting `1`, the transition is unknown, including what happens to the clicked cell.

- `H02` step 5: F started at `0`: `111010001 → 111011001`. Only F changed.
- Step 7: G started at `0`: `011011001 → 011011101`. Only G changed.

The upper neighbor stayed `1` at F and `0` at G. An unconditional flip or fixed-value write above the click cannot explain both observations; a conditional effect in an untested configuration remains possible.

## g3 — B, C, D

**Apply provisionally:** Flip the clicked cell for either starting bit.

- `H02` step 3: B started at `0`: `101110001 → 111110001`. Only B changed.
- Step 4: D started at `1`: `111110001 → 111010001`. Only D changed.

The lower neighbor stayed `1` for B and `0` for D. An unconditional flip below the click is ruled out in these cases, but branch-specific writes (set below to `1` for a `0` click and to `0` for a `1` click) would also fit.

`H02` earned terminal reward `1` because its final board matched the goal. The intermediate board comparisons—not the reward—support the transition predictions.
</trajectory_skill>

<trajectory_skill id="H03">
# P01 — Provisional click-transition skill

Read the board as `ABC / DEF / GHI`. Identify the clicked glyph and read its **original** bit. Apply the candidate changes simultaneously, skip targets outside the board, and copy all other bits. Do not trigger additional clicks. Use the same procedure regardless of the goal or remaining click budget.

### g1 — A, H, I
**Evidence:** H03 step 2: clicking A at `0` changed `011001000` → `111001000`. Only A changed. In particular, B stayed `1` and D stayed `0`, ruling out a mandatory flip of either neighbor in this observation.
**Apply provisionally:** On a `0` click, set the clicked cell to `1` and leave the rest unchanged. A `1` click is untested, and the corner example does not rule out effects in directions that were clipped or effects that leave a neighbor’s value unchanged.

### g2 — E, F, G
**Evidence:** H03 step 4: clicking E at `0` changed `100001000` → `100011000`. Only E changed. Since E is central, no immediate neighbor was clipped; every neighbor retained its bit. This rules out a mandatory flip of any immediate neighbor in this observation, but not a conditional effect or a write that preserves its value.
**Apply provisionally:** On a `0` click, set the clicked cell to `1` and leave the rest unchanged. A `1` click is untested.

### g3 — B, C, D
**Evidence:** H03 step 1: clicking D at `1` changed `011101000` → `011001000`; only D cleared, and its left neighbor was out of bounds. H03 step 3: clicking C at `1` changed `111001000` → `100001000`; C and its immediate left neighbor B cleared. F directly below C stayed `1`, ruling out a mandatory flip or clear below C in that observation.
**Apply provisionally:** On a `1` click, clear the clicked cell and its immediate left neighbor, if present. The only observed in-bounds left neighbor started at `1`, so flipping it instead of clearing it also fits. A rule that additionally clears the right neighbor also fits: D’s right neighbor was already `0`, and C’s was out of bounds. A `0` click is untested.

H03’s reward `0` means only that the final board `100011000` did not match the goal `100001001`. There was no intermediate reward, and all four recorded transitions remain evidence.
</trajectory_skill>

<trajectory_skill id="H04">
# P01 — Provisional click rules

Read the board as `ABC / DEF / GHI`. Identify the clicked glyph and read its bit **before** the click. Apply the selected branch simultaneously from the original board, skip targets outside the grid, and leave all other cells unchanged. Do not trigger further clicks. The rules below are the simplest fits to H04, not guarantees for untested boards.

## g1 — A, H, I

- **Evidence:** H04 step 2, click `I=0`: `000001010 → 000001011` (only I turns on). Step 3, click `H=1`: `000001011 → 000001001` (only H turns off).
- **Apply provisionally:** Flip the clicked bit and leave the rest unchanged. Both clicked-bit branches were observed, but only on the bottom row. A mandatory flip of the left neighbor is ruled out in both recorded cases. A left-neighbor write could still have gone unnoticed: setting H to `1` on the I click or clearing G on the H click would not change either board. Effects below the clicked cell were clipped and remain untested.

## g2 — E, F, G

- **Evidence:** H04 step 1, click `G=1`: `000001100 → 000001010` (G turns off, its immediate right neighbor H turns on, and nothing else changes).
- **Apply provisionally:** For a click on `1`, clear the clicked cell and turn its immediate right neighbor on if in bounds. Toggling that neighbor also fits because H started at `0`; the two rules differ when the neighbor starts at `1`. A click on `0` was not observed. G was on the bottom-left corner, so effects to its left or below were not tested.

## g3 — B, C, D

- **Evidence:** H04 step 4, click `D=0`: `000001001 → 000101001` (only D turns on). Step 5, click `C=0`: `000101001 → 001101001` (only C turns on).
- **Apply provisionally:** For a click on `0`, turn on only the clicked cell. The cell directly below stayed unchanged at `0` under D and at `1` under C, ruling out a mandatory flip or fixed-value write below for this branch. Other effects could still be conditional or masked by clipping or an already-matching value: for example, clearing the left neighbor fits because D has none and B was already `0` when C was clicked. A click on `1` was not observed.

H04 earned terminal reward `0` because `001101001` did not match the goal `110000110` when the click budget ran out. That outcome does not invalidate any recorded transition.
</trajectory_skill>

<trajectory_skill id="H05">
# P01 — Provisional click-transition skill

Read and return all nine bits in `ABCDEFGHI` order, laid out `ABC / DEF / GHI`. Select the glyph rule using the clicked cell’s **pre-click** bit. Apply changes simultaneously from the original board, skip off-board targets without wrapping, and leave all other cells unchanged. Do not chain clicks or use the goal or click budget to choose a rule.

## g1 — A, H, I

**Evidence:** H05 step 2 clicked H at `0`: `010000101` → `010000111`. Step 3 clicked A at `0`: `010000111` → `110000111`. In both cases only the clicked bit changed to `1`. The in-bounds east neighbor was `1` and stayed `1` in both, ruling out an unconditional east-neighbor flip on these `0` clicks.

**Procedure:** For a `0` click, provisionally set the clicked bit to `1` and copy the other eight bits. A self-toggle and a set-to-`1` rule both fit. The `1` branch, I, and neighbor effects under other board conditions remain untested.

## g2 — E, F, G

**Evidence:** H05 step 1 clicked F at `1`: `010001101` → `010000101`. Step 4 clicked F at `0`: `110000111` → `110001111`. Only F changed in each case. Its north and west neighbors were `0` and its south neighbor was `1` both times; all three stayed unchanged. These observations rule out a fixed assignment to F and an unconditional flip of any of those neighbors in the tested cases.

**Procedure:** Provisionally flip the clicked bit and copy the other eight bits. Both branches were observed at F, but E and G were not clicked. Conditional neighbor effects on other boards, including effects at offsets clipped at F, remain possible.

## g3 — B, C, D

**Evidence and procedure:** H05 contains no g3 click. Changes or non-changes to g3 cells during other glyphs’ clicks do not test g3. Neither clicked-bit branch is identified; report the prediction as undetermined rather than borrowing another glyph’s rule.

H05 earned terminal reward `0` because its final board `110001111` did not match goal `111001010`. That outcome does not invalidate any recorded transition.
</trajectory_skill>

<trajectory_skill id="H06">
# P01 skill: Predict a single click

Read the board as `ABC / DEF / GHI`. Identify the clicked cell’s glyph and **pre-click** bit, then use the matching branch below. Apply changes simultaneously from the original board, ignore off-board targets, and copy every other bit unchanged. Do not trigger additional clicks. These are working rules, not uniquely identified rules.

## g1 — A, H, I

**Evidence (H06):** H started at `0` twice: step 2, `101010100 → 101010110`; step 6, `011010000 → 011010010`. Only H changed, even though its west neighbor G started at `1` in step 2 and `0` in step 6. I also started at `0` and changed alone in step 7 (`011010010 → 011010011`). A started at `1` and changed alone in step 4 (`101010000 → 001010000`).

**Apply provisionally:** Flip only the clicked bit for either starting value. An unconditional west-neighbor flip on the `0` branch is ruled out by the H clicks. Effects below the clicked cell on that branch are untested because all three `0` clicks were on the bottom row. On the `1` branch, only A was tested, with north and west clipped.

## g2 — E, F, G

**Evidence (H06 step 3):** Clicking G at `1` changed `101010110 → 101010000`: G and its immediate east neighbor H both went `1→0`; nothing else changed.

**Apply provisionally:** For a click at `1`, clear the clicked cell and, as a working prediction, clear its immediate east neighbor if present. Flipping that neighbor instead fits equally well: the only observed east neighbor started at `1`. A self-only rule is ruled out for this click. Other placements, an east neighbor starting at `0`, and the entire clicked-`0` branch are unresolved.

## g3 — B, C, D

**Evidence (H06):** D started at `1` and changed alone in step 1 (`101110100 → 101010100`). B started at `0` and changed alone in step 5 (`001010000 → 011010000`).

**Apply provisionally:** Flip only the clicked bit for either starting value. Both clicks had an in-bounds east neighbor at `1` that stayed `1`, ruling out an unconditional east flip for those conditions. Setting east to `1` would also fit, so an east neighbor at `0` remains untested. North of B and west of D were clipped in their respective branches.

H06 earned terminal reward `0` because `011010011` did not match the goal `101000011`. That outcome does not invalidate any recorded transition; neither the goal nor the remaining click budget enters the prediction.
</trajectory_skill>

<trajectory_skill id="H07">
# P01 — Provisional click rules

Read the board as `ABC / DEF / GHI`. Identify the clicked glyph and branch on the clicked cell’s **pre-click** bit. Apply the candidate updates simultaneously from the original board, clip off-board targets rather than wrapping, and copy every other bit unchanged. Do not trigger further clicks.

## g1 — A, H, I
- **Evidence:** H07 step 3, `I=0`: `000000000 → 000000001`. Step 4, `H=0`: `000000001 → 000000011`. Only the clicked bit rose in either case. In step 4, the right neighbor `I` stayed `1`, ruling out flipping or clearing it in that case, but not setting it to `1`.
- **Apply provisionally:** On a `0` click, set the clicked bit to `1` and leave the rest unchanged. Other neighbor effects could have been hidden by bits already at the assigned value. The `1` branch was not tested, so setting and toggling the clicked bit are not yet distinguishable.

## g2 — E, F, G
- **Evidence:** H07 step 1, `G=1`: `011000110 → 011000000`. Only `G` and its immediate right neighbor `H` fell to `0`. The farther-right `I` stayed `0`, ruling out flipping the entire bottom row here, but not clearing it.
- **Apply provisionally:** On a `1` click, clear the clicked cell and its immediate right neighbor if in bounds. Flipping those two bits also fits because both started at `1`; the effect on a right neighbor starting at `0` is unresolved. The `0` branch was not tested.

## g3 — B, C, D
- **Evidence:** H07 step 2, `C=1`: `011000000 → 000000000`. Only `C` and its immediate left neighbor `B` fell to `0`. The farther-left `A` stayed `0`, ruling out flipping the entire top row here, but not clearing it.
- **Apply provisionally:** On a `1` click, clear the clicked cell and its immediate left neighbor if in bounds. Flipping those two bits also fits because both started at `1`; the effect on a left neighbor starting at `0` is unresolved. The `0` branch was not tested.

H07’s terminal reward of `1` confirms that the final board matched the goal. The before/after boards—not the reward—are the evidence for individual transitions.
</trajectory_skill>

<trajectory_skill id="H08">
# P01 — Provisional click rules

Read and return the board in `ABCDEFGHI` order, left to right and top to bottom. Find the clicked cell’s glyph and read its **original** bit. Apply the corresponding rule below simultaneously, skip off-board targets without wrapping, and leave unlisted cells unchanged. Do not chain clicks. These are working predictions for new boards, not guarantees beyond the recorded conditions.

## g1 — A, H, I

- **Evidence:** H08 step 3, `I`: `000100001 → 000100000`. Only I changed, from `1` to `0`. This rules out a flip of any other in-board cell on that click, but not a write that left a cell at its existing value.
- **Apply:** For a clicked `1`, provisionally clear it with no neighbor changes. No g1 click on a `0` was recorded, so its effect is unknown. The bottom-right example also cannot reveal effects aimed beyond that corner.

## g2 — E, F, G

- **Evidence:** H08 steps 1–2, repeated `E`: `000101001 → 000111001 → 000100001`. With E initially `0`, only E changed to `1`; with E initially `1`, both E and its right neighbor F changed to `0`. F started at `1` both times, ruling out a right-neighbor flip on the first click and a self-only rule on the second.
- **Apply:** From `0`, provisionally set the clicked cell to `1` only. From `1`, clear it and provisionally clear its immediate right neighbor if present. With that neighbor initially `0`, clearing and toggling would differ; neither branch was tested with that input.

## g3 — B, C, D

- **Evidence:** H08 steps 4–6: `D`: `000100000 → 000000000`; then `C` twice: `000000000 → 001000000 → 010000000`. D cleared with no left neighbor. C first turned on by itself, then cleared while B, immediately to its left, turned on. The second C click rules out a self-only rule for that condition.
- **Apply:** From `0`, provisionally set the clicked cell to `1` only. From `1`, clear it and provisionally set its immediate left neighbor to `1` if present. D is consistent with clipping. Setting and toggling the left neighbor both fit the observed `0 → 1`; a left neighbor already at `1` was not tested. The `0` branch was observed only on an all-zero board at C.

H08’s terminal reward of `1` means the final board matched the recorded goal. It does not validate untested cases or make the transitions depend on the goal or clicks remaining.
</trajectory_skill>

<trajectory_skill id="H09">
# P01 — Provisional click rules

Read and return the full board in `ABCDEFGHI` order, left to right and top to bottom. Look up the clicked cell’s glyph and its **pre-click** bit. Apply the predicted changes simultaneously from the original board, skip off-board offsets without wrapping, and leave all other cells unchanged. Do not trigger another click.

## g1 — A, H, I

**Evidence (H09):** Clicking `I=0` (`010110000 → 010110001`) and `H=0` (`011110001 → 011110011`) changed only the clicked bit, from 0 to 1. Neither click toggled its in-bounds left neighbor. Both left neighbors were already 0, so clearing the left neighbor would also fit.

**Apply:** For a clicked 0, provisionally set it to 1 and leave the rest unchanged. Other neighbor configurations may distinguish this from a rule that writes a value already present. No g1 click on a 1 was recorded, so that branch is unknown.

## g2 — E, F, G

**Evidence (H09):** No g2 button was clicked. Seeing g2 cells remain unchanged during other glyphs’ clicks does not reveal what a g2 click does.

**Apply:** Neither input branch supports a prediction, including whether the clicked bit changes. Use a directly observed g2 transition before inferring a rule.

## g3 — B, C, D

**Evidence (H09):**
- `C=0`: `010110001 → 011110001`. Only C changed; its left neighbor B stayed 1.
- `D=1`: `011110011 → 011010011`. Only D changed; there is no in-bounds left neighbor.
- `B=1`: `011010011 → 101010011`. B went to 0 and its left neighbor A went from 0 to 1.
- `C=1`: `101010011 → 110010011`. C went to 0 and its left neighbor B went from 0 to 1.

**Apply:** Provisionally flip the clicked bit. For a clicked 0, predict no other change. For a clicked 1, provisionally set the immediate left neighbor to 1 if it exists. The clicked-0 example rules out an unconditional left toggle in that case, but setting the left neighbor to 1 would have been invisible. For clicked 1s, toggling and setting the left neighbor to 1 both fit: no recorded click in that branch had a left neighbor already at 1.

H09 earned terminal reward 0 because its final board `110010011` differed from the goal `010000100`. That does not invalidate any recorded transition; there was no intermediate reward.
</trajectory_skill>

<trajectory_skill id="H10">
# P01 — Provisional one-click rules

Read the board as `ABC / DEF / GHI`. Identify the clicked glyph and read the clicked cell’s **original** bit. Apply the matching rule simultaneously, skip targets outside the board, and leave all other cells unchanged under the provisional model. Do not chain clicks. If the clicked bit has no recorded case, report the prediction as undetermined rather than assuming the opposite operation.

## g1 — A, H, I

**Apply when clicked bit is 0:** Set the clicked cell to 1.  
**Evidence:** H10 step 1, I: `110101000 → 110101001`; step 4, H: `000001001 → 000001011`. Only the clicked cell changed in each case, ruling out an unconditional flip of any other cell that was in bounds in those clicks. Setting to 1 and toggling both fit. The `1` branch and offsets clipped in both observations remain untested.

## g2 — E, F, G

**Apply when clicked bit is 1:** Set the clicked cell to 0.  
**Evidence:** H10 step 5, F: `000001011 → 000000011`. Only F changed; for example, west neighbor E stayed 0 and south neighbor I stayed 1. Unconditional flips at those offsets do not fit this case, but writes that preserve existing bits or effects under other conditions are not ruled out. Clearing and toggling F both fit. The `0` branch and offsets off-board at F remain untested.

## g3 — B, C, D

**Apply when clicked bit is 1:** Set the clicked cell and its immediate west neighbor to 0, skipping the west neighbor if it is off-board.  
**Evidence:** H10 step 2, D: `110101001 → 110001001`, only D changed and west was off-board. Step 3, B: `110001001 → 000001001`, both B and its west neighbor A changed from 1 to 0; nothing else changed. This rules out a self-only rule for B’s recorded case. The west effect is consistent with clipping, but clearing west and toggling west both fit: no in-bounds west neighbor starting at 0 was tested. The clicked-`0` branch is also untested.

H10 earned terminal reward 0 because its final board `000000011` differed from the goal `010000010`. That mismatch does not invalidate any recorded transition.
</trajectory_skill>

<trajectory_skill id="H11">
# P01 — Provisional click rules

Read the board in `ABCDEFGHI` order, left to right and top to bottom. Identify the clicked glyph and read its bit **before** the click. Apply effects simultaneously to a copy of the original board, skip off-board targets without wrapping, and leave unlisted cells unchanged in the working model. Do not chain clicks.

## g1 — A, H, I

**Evidence:** H11 contains no g1 clicks. H changes when G is clicked (step 6), which shows an effect of G, not how H behaves when clicked.

**Apply:** Neither the `0` nor the `1` branch is known. Do not assume a g1 click is a no-op or flips itself.

## g2 — E, F, G

**Evidence:** In H11 step 5, F starts at `1` and only F changes to `0`; its east neighbor is off-board. In step 6, G starts at `1`, G changes to `0`, and its immediate east neighbor H changes from `0` to `1`. Every other bit stays unchanged in each step.

**Apply:** For a clicked `1`, provisionally change it to `0` and predict that an in-bounds east neighbor starting at `0` becomes `1`. Setting east to `1` and flipping east both fit; they disagree when east starts at `1`, which was not tested. The clicked-`0` branch is also untested.

## g3 — B, C, D

**Evidence:** In H11 steps 1 and 3, D and C start at `0` and only the clicked bit changes to `1`. In steps 2 and 4, C and D start at `1` and change to `0`; C also changes its immediate west neighbor B from `1` to `0`, while D has no west neighbor. The repeated C click in step 3 leaves B at `0`, ruling out flipping west on every C click.

**Apply:** Provisionally flip the clicked bit. For a clicked `1`, predict that a west neighbor starting at `1` becomes `0`; clearing and flipping west both fit, so west starting at `0` is unresolved. For a clicked `0`, use self-only as a working default: the observations do not rule out clearing a west neighbor that starts at `1`.

H11 earned terminal reward `1` because its final board `001010011` matched the goal. The before/after boards, not the reward, support the individual transition rules.
</trajectory_skill>

<trajectory_skill id="H12">
# P01 skill: Predict one click from the original board

Read the nine bits as `ABC / DEF / GHI`. Find the clicked glyph and read its bit **before** the click. Apply the provisional rule below to a copy of the original board, using that original board for every condition. Skip targets outside the board (no wraparound), leave all other bits unchanged, and return all nine bits in `ABCDEFGHI` order. Do not chain clicks or use the goal or remaining budget to choose a rule.

## g1 — A, H, I

**Evidence:** H12 step 5, `I=0`: `000010000 → 000010001`. Only I changed. In particular, F and H stayed `0`, and diagonal E stayed `1`.

**Procedure:** For a `0` click, provisionally set only the clicked cell to `1`. The I observation rules out unconditional flips of its in-bounds neighbors in that case, but cannot detect a write that leaves a bit unchanged or an effect in a clipped direction. No `1` click was recorded.

## g2 — E, F, G

**Evidence:** H12 step 1, `E=0`: `010100000 → 010110000`. Only E changed. All eight surrounding cells were in bounds; B and D stayed `1`, and the other six stayed `0`.

**Procedure:** For a `0` click, provisionally set only the clicked cell to `1`. This observation rules out a fixed neighbor flip for that branch, but not conditional effects on other boards or writes that happened to preserve the existing bits. No `1` click was recorded.

## g3 — B, C, D

**Evidence:** H12 step 2, `D=1`: `010110000 → 010010000`; only D cleared, and its west target was out of bounds. The repeated C clicks distinguish the two branches: step 3, `C=0`, `010010000 → 011010000`, changed only C and left west neighbor B at `1`; step 4, `C=1`, `011010000 → 000010000`, cleared both C and B.

**Procedure:** Provisionally flip the clicked bit. If it started at `0`, leave neighbors alone. If it started at `1`, provisionally clear the immediate west neighbor when in bounds. The `0` click at C rules out clearing or flipping its west neighbor in that recorded case. The `1` click at C shows west `1 → 0`, but **clearing and flipping both fit**: no `1` click with an in-bounds west neighbor already at `0` was recorded, and D’s clipped west target does not resolve that case. Other neighbor effects on untested boards remain possible.

H12’s terminal reward of `1` confirms that the final board matched the goal. The individual before/after boards, not the reward, support the transition rules.
</trajectory_skill>

<trajectory_skill id="H13">
# P01 skill: Predict one click

Read the board in `ABCDEFGHI` order, left to right and top to bottom. Find the clicked cell’s glyph and its **pre-click** bit. The simplest model consistent with H13 is to flip only the clicked bit. Use that as a provisional prediction for the observed branches, not as a universal rule. Apply any effects simultaneously from the original board, clip off-board offsets without wrapping, and leave all other cells unchanged. Do not trigger another click.

## g1 — A, H, I

**Evidence (H13):** Clicking `0` flipped only the clicked cell at I (step 4), A (step 5), and H (step 6). Clicking `1` at I flipped only I (step 2). The two I clicks show both directions of the flip.

**Apply:** Predict a self-only flip for either input bit. The observations rule out any proposed effect that would have changed an in-bounds neighbor on those boards. They do not rule out an extra southwest flip on `0` (off-board in all three tests), an extra east flip on `1` (off-board at I), or effects conditional on untested board patterns.

## g2 — E, F, G

**Evidence (H13, step 1):** Clicking E at `0` changed `000100001` to `000110001`: only E changed. All eight immediate neighbors were in bounds, so an unconditional immediate-neighbor flip on the `0` branch is inconsistent with this observation. A conditional effect could still fit: clearing the north neighbor would have left it unchanged because it was already `0`.

**Apply:** For `0`, provisionally set the clicked cell to `1` and copy the other bits. No g2 cell was clicked at `1`; even a self-only flip on that branch is an untested guess.

## g3 — B, C, D

**Evidence (H13):** Clicking B at `0` changed `000110000` to `010110000` (step 3); clicking D at `1` changed `110110011` to `110010011` (step 7). Each changed only the clicked cell.

**Apply:** Provisionally flip only the clicked bit for either input. The observations rule out additional changes on those specific boards, but an extra north flip on `0` or west flip on `1` would have been clipped in the respective tests and remains possible.

H13 ended at `110010011`, not the goal `001001111`. Reward `0` records that final mismatch; it does not invalidate any observed transition.
</trajectory_skill>

<trajectory_skill id="H14">
# P01 — Provisional click-transition skill

Read the board as `ABC / DEF / GHI`. Identify the clicked button’s glyph and its **original** bit. Apply the chosen changes simultaneously, skip targets outside the grid without wrapping, leave all other cells unchanged, and return the full board in `ABCDEFGHI` order. Changed-cell lists below come from comparing all nine bits before and after each click; step numbers are from trajectory **H14**.

## g1 — A, H, I

- **Evidence:** Step 1 (`I=0`) changed only `I: 0→1`. Steps 2 and 8 (`H=1`) changed only `H: 1→0`; step 7 (`I=1`) changed only `I: 1→0`. In the two `H=1` clicks, every in-bounds immediate neighbor was `1` in step 2 and `0` in step 8, yet none changed.
- **Apply provisionally:** Flip only the clicked bit. The paired H clicks rule out unconditional flips or fixed-value writes to those neighbor offsets for the `1` branch. They do not test southward effects. For the `0` branch, I’s in-bounds neighbors were already `1`, so a write of `1` would be invisible, but a flip would not. A was never clicked.

## g2 — E, F, G

- **Evidence:** Step 3 (`G=1`) changed `G: 1→0` and its east neighbor `H: 0→1`. Step 4 (`E=1`) changed `E: 1→0` and its east neighbor `F: 1→0`. No other bits changed. Both east-neighbor values were tested, ruling out a fixed-value write there.
- **Apply provisionally:** On `1`, flip the clicked cell and its immediate east neighbor, if present. For F, the east target is off-board, so this candidate predicts flipping only F. Silent writes elsewhere are not excluded: for example, writing `0` northwest would fit both observations because E’s northwest cell was already `0` and G has no northwest cell. The `0` branch is entirely untested.

## g3 — B, C, D

- **Evidence:** Step 5 (`D=1`) changed only `D: 1→0`; step 6 (`C=0`) changed only `C: 0→1`.
- **Apply provisionally:** Flip only the clicked bit. Each branch has just one boundary example. These clicks rule out unconditional flips of the neighbors present in those cases, but not writes that preserve the observed bits (for example, writing `0` east of D or west of C). B and offsets clipped in the recorded clicks remain untested.

H14’s terminal reward of `0` means the final board `001000000` missed the goal `010000101`. It does not invalidate any recorded transition; neither the goal nor the click budget selects the transition rule.
</trajectory_skill>

<trajectory_skill id="H15">
# P01 provisional click rules

Read the board as `ABC / DEF / GHI`. Look up the clicked button’s glyph and read its **pre-click** bit. Apply predicted changes simultaneously from the original board, clip off-board targets without wrapping, and leave all other cells unchanged. Do not trigger further clicks. The changes listed below are the complete before/after differences.

### g1 — A, H, I
**Working rule:** Flip the clicked bit only. In H15 steps 1 and 8, A changed `1→0`; in steps 3 and 6, H changed `0→1` and then `1→0`. No other cell changed on any of these clicks. This rules out a mandatory in-bounds neighbor flip in those cases, but not a neighbor effect conditioned on a board pattern that was never tested.

### g2 — E, F, G
**Working rule:** Flip the clicked bit. For a click on `1`, also predict that an in-bounds east neighbor changes `0→1` if it was `0`. In H15 step 2, E changed `1→0` and F changed `0→1`, ruling out a self-only rule for that click. At the right edge, F alone changed `1→0` in step 5 and `0→1` in step 7, consistent with clipping the east target. These edge clicks do not test what a `0` click does when an east neighbor exists. The trace also cannot distinguish flipping the east bit from setting it to `1` on a `1` click.

### g3 — B, C, D
**Working rule for a click on `1`:** Clear the clicked bit and, if the in-bounds west neighbor was `0`, predict that it becomes `1`. In H15 step 4, B changed `1→0` and A changed `0→1`, ruling out a self-only rule for that click. Flipping the west bit and setting it to `1` both fit. No `0` click, west neighbor already at `1`, or clipped west target was observed for g3. Use the supplied clipping convention for off-board targets, and flag untested cases rather than treating a guess as established.

H15 ended at `000101101`, not the goal `011110001`, so it earned terminal reward `0`. That outcome does not invalidate any recorded transition; neither the goal nor the remaining click count selects the rule.
</trajectory_skill>

<trajectory_skill id="H16">
# P01 — Provisional click rules

Read and return the board in `ABCDEFGHI` order (top row `ABC`, middle `DEF`, bottom `GHI`). Find the clicked cell’s glyph and read its **original** bit. For a prediction, copy the board, apply the chosen rule simultaneously, skip off-board targets without wrapping, and leave all other cells unchanged. Do not trigger another click.

## g1 — A, H, I

- **Evidence:** H16 step 4, `110100001 → 010100001`, changed only A from 1 to 0. Step 6, `011100001 → 111100001`, changed only A from 0 to 1.
- **Apply provisionally:** Flip the clicked bit and leave the rest unchanged. Both bit values were tested, but only at corner A, where B and D were 1 and E was 0 in both cases. An unconditional flip of an in-bounds neighbor is ruled out there; setting B or D to 1 would have been invisible. Other positions and neighbor patterns remain untested.

## g2 — E, F, G

- **Evidence:** H16 step 2, `110110001 → 110101001`, cleared E and turned its east neighbor F from 0 to 1. Step 3, `110101001 → 110100001`, cleared only F, whose east neighbor is off-board.
- **Apply provisionally:** For a clicked 1, clear it and set its immediate east neighbor to 1 if in bounds. A self-only rule cannot explain step 2. Setting east to 1 and flipping east both fit: the only observed in-bounds east target started at 0. What happens when east starts at 1, or when the clicked bit is 0, is unresolved.

## g3 — B, C, D

- **Evidence:** H16 step 1, `110010001 → 110110001`, changed only D from 0 to 1. Step 5, `010100001 → 011100001`, changed only C from 0 to 1.
- **Apply provisionally:** For a clicked 0, set it to 1 and leave the rest unchanged. The observations rule out required extra in-bounds flips in those two cases, but not a rule that clears the cell below: it was already 0 both times. No g3 click on a 1 was recorded.

H16 earned terminal reward 0 because `111100001` did not match the goal `001110010`. That does not invalidate any recorded transition; the goal and remaining click count are not inputs to the click rule.
</trajectory_skill>

<trajectory_skill id="H17">
# P01 — Provisional transition skill

Read and return the nine bits in `ABCDEFGHI` order, laid out as `ABC / DEF / GHI`. Choose the rule by glyph and by the clicked cell’s **original** bit. Apply changes simultaneously from the original board, skip out-of-bounds targets without wrapping, and leave unlisted cells unchanged. Do not trigger chained clicks.

The H17 step references below list every changed cell; all other cells stayed unchanged. H17 earned reward 1 because its final board matched the goal, not because individual clicks earned rewards. The goal and remaining budget do not affect the rules.

## g1 — A, H, I

**Apply provisionally:** Flip only the clicked bit, whether it starts at 0 or 1.

**Evidence and limits:** H17 step 2 changed only `A: 0→1`; step 4 changed only `A: 1→0`; step 7 changed only `I: 1→0`. These clicks rule out a mandatory flip of any neighbor that was in bounds for the recorded click. They do not rule out effects that are clipped or conditional on untested board states. H was not clicked, and the only `0` click was at A.

## g2 — E, F, G

**Apply provisionally:** Flip the clicked bit. For either starting bit, set the immediate right neighbor to `1` if it exists. This predicts no right-neighbor update at F.

**Evidence and limits:** H17 step 5 changed `G: 0→1` and `H: 0→1`; step 8 changed `E: 1→0` and `F: 0→1`. A self-only rule fails on both clicks. The right neighbor started at `0` both times, so setting it to `1` and flipping it are both consistent with the evidence and may differ when it starts at `1`. F itself was not clicked.

## g3 — B, C, D

**Apply provisionally:** Flip the clicked bit. If it started at `1`, also set the immediate left neighbor to `1` if it exists. If it started at `0`, make no neighbor update.

**Evidence and limits:** H17 steps 1 and 3 changed only `C: 0→1` and `B: 0→1`, respectively. Their left neighbors stayed at `0` and `1`, respectively, ruling out an unconditional left flip or a constant left write for the recorded `0` clicks. Clicking B again in step 6 changed `B: 1→0` and `A: 0→1`, ruling out a self-only rule for that click. Setting and flipping the left neighbor are indistinguishable in that one `1` click because A started at `0`. D and effects above the clicked cell were not tested.
</trajectory_skill>

<trajectory_skill id="H18">
# P01 — Provisional click rules

Read the board in `ABCDEFGHI` order, left to right and top to bottom. Identify the clicked glyph and its **pre-click** bit. Apply the selected rule simultaneously to a copy of the original board, omit off-board targets, leave all other cells unchanged, and do not trigger further clicks. H18’s terminal reward of 1 confirms that the final board matched the goal; the individual before/after boards are the evidence for the rules.

## g1 — A, H, I

**Evidence:** In H18 steps 2, 5, and 7, H and I each changed `1→0`, and A changed `0→1`. No other cell changed on any of these clicks.

**Apply provisionally:** Flip only the clicked cell. This fits both observed input bits, but does not rule out conditional neighbor effects. For example, setting the right neighbor to `1` on a `1` click would also fit: H’s right neighbor was already `1`, and I had none. Toggling H’s right neighbor on that click is ruled out because I stayed `1`.

## g2 — E, F, G

**Evidence:** In H18 steps 1 and 3, clicking G or E at `1` changed the clicked cell to `0` and its right neighbor from `0→1`. Clicking E again at `0` changed E to `1` while F stayed `1` (step 4). All other cells stayed unchanged. The repeat rules out a fixed toggle of both cells.

**Apply provisionally:** Flip the clicked cell. If its original bit was `1`, set the right neighbor to `1` if it exists; otherwise leave neighbors alone. The observed `(clicked, right)` pairs were `(1,0)` and `(0,1)` only. Always setting the right neighbor to `1` also fits, as does toggling it only on `1` clicks. The right-edge click at F was not tested; the proposed rule clips the right-neighbor update there.

## g3 — B, C, D

**Evidence:** In H18 step 6, clicking D at `1` changed only D (`1→0`). No g3 click at `0` was recorded.

**Apply provisionally:** For a `1` click, use a self-only flip as the simplest fit. The `0` branch is unidentified; a self-only flip there would be a guess. The D observation rules out flipping any of its in-bounds neighbors on that board, but cannot test a left-neighbor effect: D is on the left edge. Nor does it rule out an update that leaves a neighbor’s value unchanged, such as setting E to `1` when E is already `1`.
</trajectory_skill>

<trajectory_skill id="H19">
# P01 — Provisional click rules

Read and return the board in `ABC/DEF/GHI` order. Select the rule by glyph and by the clicked cell’s **pre-click** value. Compute all updates from the original board, apply them simultaneously, skip out-of-bounds targets, and leave all other cells unchanged. Do not trigger another click.

## g1 — A, H, I
**Evidence (H19):** Step 2, A: `110011010 → 010011010`; step 5, H: `010100010 → 010100000`; step 6, A: `010100000 → 110100000`; step 7, I: `110100000 → 110100001`. Only the clicked cell changed. A changed in both directions, ruling out a fixed assignment to A.

**Apply:** Flip the clicked bit and provisionally leave its neighbors unchanged. The recorded clicks rule out neighbor flips that would have changed those boards, not conditional effects on other boards. For example, clearing the southeast neighbor on a 0-click would have been invisible: A’s southeast neighbor was already 0, and I’s was out of bounds.

## g2 — E, F, G
**Evidence (H19):** Step 3, E on 1: `010011010 → 010000010`; E and its east neighbor F both went `1→0`. Step 8, G on 0: `110100001 → 110100101`; only G changed, and its in-bounds east neighbor H stayed 0.

**Apply:** Flip the clicked bit. As a working rule, clear the east neighbor on a 1-click and leave neighbors unchanged on a 0-click. If the east neighbor starts at 0 on a 1-click, clearing and flipping it give different predictions; H19 does not distinguish them. Clearing east on *both* branches also fits, because H was already 0. Unconditionally flipping east on both branches does not fit: it would have changed H.

## g3 — B, C, D
**Evidence (H19):** Step 1, B: `100011010 → 110011010`; step 4, D: `010000010 → 010100010`. Both were 0-clicks, and only the clicked bit changed.

**Apply:** On a 0-click, provisionally set the clicked bit to 1 and leave the rest unchanged. No 1-click was recorded, so flipping the clicked bit and always setting it to 1 remain possible. Neighbor changes are ruled out on the two recorded boards, not on every board.

H19’s terminal reward of 1 confirms the final goal match. The individual before/after boards—not the goal or click budget—support the transition rules.
</trajectory_skill>

<trajectory_skill id="H20">
# P01 — Provisional click-transition skill

Read and return the board in `ABCDEFGHI` order, left to right and top to bottom. Look up the clicked glyph and read the clicked bit **before** making any changes. Apply all effects simultaneously from the original board, clip off-board targets, leave untargeted cells unchanged, and do not trigger chained clicks.

### g1 — A, H, I
- **Evidence (H20):** H: `101111000 → 101111010`; I: `101111010 → 101111011`. Each click changed only the clicked cell from `0` to `1`. These observations rule out an unconditional north-neighbor flip: E and F, respectively, stayed `1`. Setting the north neighbor to `1` would also fit, since it was already `1` both times. Both clicks were on the bottom row, so a southward effect was not tested in bounds.
- **Apply provisionally:** For a `0` click, write `1` at the clicked cell and preserve the other bits as a baseline. A at the top edge and other neighbor configurations are extrapolations.

### g2 — E, F, G
- **Evidence (H20):** E: `101101000 → 101111000`. Only E changed from `0` to `1`. All eight surrounding cells were in bounds and unchanged, ruling out an unconditional flip of any of those neighbors for this click. Conditional effects remain possible: for example, setting the west neighbor to `1` would have been invisible because D was already `1`.
- **Apply provisionally:** For a `0` click, write `1` at the clicked cell and preserve the other bits as a baseline. F and G were not clicked, so boundary placements are untested for g2.

### g3 — B, C, D
- **Evidence (H20):** B: `101111011 → 111111011`. Only B changed from `0` to `1`. Its south neighbor E stayed `1`, ruling out an unconditional southward flip but not a write of `1`. A northward effect would have been clipped at B, so it was not tested in bounds.
- **Apply provisionally:** For a `0` click, write `1` at the clicked cell and preserve the other bits as a baseline. C and D were not clicked.

**Unresolved for every glyph:** No click started on a `1`, so toggling and setting the clicked cell to `1` are indistinguishable in the data. Do not assume either behavior for a `1` click or treat the self-only baseline as proven on new boards. H20’s terminal reward of `1` confirms only that the final board matched the goal; the before/after boards supply the transition evidence.
</trajectory_skill>