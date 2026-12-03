## Q01 skill: classify, rearrange, verify

Before every press, locate both cards of the inspected color: **K1 → red, K2 → blue, K3 → green**. Use `BOTH_LEFT` for positions 1–3, `BOTH_RIGHT` for positions 4–6, and `SPLIT` for one in each half. All positions below refer to the queue **before** the press. A move preserves the relative order of the other cards.

### K1 — red
- **BOTH_LEFT:** Swap the two reds. H02.1 swaps positions 1 and 3; H04.2 swaps 2 and 3, ruling out a fixed positional swap.
- **SPLIT:** Move the right-half red to the front. H01.2, H11.2, and H08.1 pull it from positions 4, 5, and 6, respectively.
- **BOTH_RIGHT:** Moving position 4 to the back (rotating the last three left) fits H05.2 and H09.2–3. In every recorded example, position 4 is also the earlier red, so *move the earlier red to the back* fits too. Reds at 5 and 6 would distinguish them.

### K2 — blue
- **BOTH_LEFT:** Move the later blue to the back: H12.3 moves position 3, while H15.3 moves position 2. The blues are adjacent in every recorded example, so *move the card immediately after the first blue to the back* also fits. Blues at 1 and 3 would distinguish them.
- **SPLIT:** Swap the two blues. H08.4 swaps positions 3 and 4; H15.4 swaps 1 and 6.
- **BOTH_RIGHT:** Moving position 4 to the front fits H01.3 and H02.3. Both pull the earlier blue, so *move the earlier blue to the front* also fits. Blues at 5 and 6 would distinguish them.

### K3 — green
- **BOTH_LEFT:** Moving position 1 to the back (rotating the whole queue left) fits H03.1 and H16.1, with greens at 1/2 and 1/3. *Move the earlier green to the back* also fits. Greens at 2 and 3 would distinguish them.
- **SPLIT:** Move the right-half green to the back. H02.2 moves it from 5; H14.1 moves it from 4 and shifts positions 5 and 6 forward, ruling out a simple swap with the last card. Position 6 was not tested; the move rule predicts a no-op there.
- **BOTH_RIGHT:** Swap the two greens. H01.4, H04.8, and H08.2 cover 4/5, 4/6, and 5/6.

For a future target, search within the press budget, recomputing the case after each move. Prefer paths that work under all retained rules; if a prediction differs, keep the alternatives until a distinguishing observation. Count no-ops as presses and compare the exact ordered IDs with the target. Failed runs still supply valid transitions: H14.1 supports the green move even though H14 exhausted its budget elsewhere.