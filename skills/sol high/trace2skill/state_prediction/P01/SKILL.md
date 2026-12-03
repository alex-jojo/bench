---
name: p01-next-state
description: Predict the complete state after one action.
---

## Transition rules

- Compare all nine cells in `ABCDEFGHI` order using each click's immediate before and after boards, including repeated clicks and steps from failed attempts. Group observations by glyph and the clicked cell's pre-click bit. Cite the attempt, step, and button; describe changed cells by row/column offset and `old→new` value. Net changes, goal agreement, and terminal reward do not establish an individual click's effect.
- Replay each candidate rule against the full recorded after-state in its branch, checking changed and unchanged cells. Re-read the clicked bit for every click. If two clicks at the same position start from boards that differ only at the clicked cell, compare them to isolate the role of that bit. Restoring the clicked bit does not prove the two clicks affected the same cells.
- Compare relative offsets across positions. Clip off-board offsets without wrapping: a clipped offset is untested, so look for an in-bounds example in the same branch. At each in-bounds offset, check both original target values when available. A lone `0→1` fits either a toggle or a set; a lone `1→0` fits either a toggle or a clear. An unchanged bit rules out an unconditional toggle, but can reflect a same-value write or an unmet condition. Seeing both `0→0` and `1→1` at the same offset in the same branch also rules out a constant write. Leave untested branches and effects that the evidence cannot distinguish unresolved.
- For a supplied board and click, select the branch from the clicked cell's original bit. Apply in-bounds effects simultaneously from the original board, preserve unaffected cells, and do not chain clicks. Return the complete `ABCDEFGHI` state if all viable rules agree on it, even if the rules differ elsewhere. Otherwise report the determined bits, name the uncertain cells, and state the assumptions behind any conditional prediction. If no board and click are supplied, report supported effects and open questions without inventing a board.

### P01 evidence examples

- **H03, g1 on 0:** Step 2 at corner A changed only A (`0→1`). Clipped offsets and the on-1 branch were not tested in H03.
- **H03, g2 on 0:** Step 4 at center E changed only E (`0→1`); I remained mismatched with the goal. All eight neighbors were in bounds, ruling out unconditional neighbor toggles on this branch but not conditional effects or same-value writes.
- **H03, g3 on 1:** Step 1 at D changed only D (`1→0`), with the left offset clipped. Step 3 at C changed C and its left neighbor B (`1→0`). Clearing self and left fits both steps, but H03 did not test an in-bounds left neighbor starting at 0 or the g3 on-0 branch.
- **Repeated clicks and goal agreement:** H05's two F clicks canceled in the final board but each supplied transition evidence. H09's repeated C clicks illustrate why the pre-click bit must be read anew. H06's G click changed H, immediately to its right, from `1→0` even though H already matched the goal; that observation alone does not distinguish a clear from a toggle.
