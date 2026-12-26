# P01 — Predict one click

Read the board in `ABC / DEF / GHI` order. Choose the rule by glyph and by the clicked cell’s **original** bit. Flip the specified bits simultaneously (`0 ↔ 1`). Ignore targets outside the grid; never wrap to another row or trigger another click. Return all nine bits in `ABCDEFGHI` order. Use every before/after pair as evidence: terminal reward only says whether the final board matched the goal.

## g1 — A, H, I

**Apply:** Flip only the clicked cell, whether it starts at `0` or `1`.

**Evidence:** In H02, A changes `001110001 → 101110001` and later `111011001 → 011011001`, with no other changes. H starts at `0` in H01 (`111100001 → 111100011`) and at `1` in H02 (`001110011 → 001110001`); both clicks change only H. I likewise changes alone in H08 and H20.

## g2 — E, F, G

**Apply:** Flip the clicked cell. If it started at `1`, also flip its immediate right neighbor: E targets F, G targets H, and F has no in-bounds target. If it started at `0`, flip only the clicked cell.

**Evidence:** H08 clicks E twice: `000101001 → 000111001 → 000100001`. The first click leaves F at `1`; the second flips F to `0`. H15 shows the opposite neighbor change on an E=`1` click: `010110101 → 010101101` flips F from `0` to `1`. G flips H in both directions across H04 and H06. F=`1` changes only F in H11 (`001011101 → 001010101`), leaving G unchanged rather than wrapping.

## g3 — B, C, D

**Apply:** Flip the clicked cell. If it started at `1`, also flip its immediate left neighbor: B targets A, C targets B, and D has no in-bounds target. If it started at `0`, flip only the clicked cell.

**Evidence:** H08 clicks C twice: `000000000 → 001000000 → 010000000`. Only the second click flips B. H12 shows that C=`1` also flips B from `1` to `0` (`011010000 → 000010000`), so the effect is a flip, not a fixed assignment. H02’s B=`0` click leaves A unchanged; H01 and H10’s B=`1` clicks flip A in opposite directions. D=`1` changes only D in H11 (`001111101 → 001011101`), with no wrap to C.

**Limits:** These shared rules fit the recorded changes. Unseen context-dependent exceptions are not ruled out. For example, G was not clicked at `0` with H=`1`; leaving H unchanged there is inferred from E’s `0` branch. Effects in directions that are always clipped for a glyph cannot be determined and do not affect this layout.