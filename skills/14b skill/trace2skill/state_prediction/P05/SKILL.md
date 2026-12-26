# Complete skill directory

## File SKILL.md

---
name: p01-next-state
description: Recover the three glyph rules and predict a board after one specified click.
---

## Task interface

The input gives a 3 by 3 binary board and one button to click.
Cells are ordered A through I, left to right and top to bottom.
The visible layout maps each button to one of the three glyphs.
Return one JSON object with a nine-character binary next_state string.


**Rule Application**: Use the defined glyph rules to compute the next_state string. For each click:
1. Check the clicked cell's pre-click value (0 or 1).
2. Apply the corresponding glyph rule (e.g., g1 with 0 toggles cell and down neighbor).
3. Clip changes at board boundaries (e.g., no effect below row 3 or right of column 3).
4. Ensure all changes are applied simultaneously using the original board state.

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.

**Glyph Rules (from H07 success and observed patterns):**
- **g1**: Clicking a `g1` button with value **0** flips the clicked cell and its **down** neighbor (e.g., clicking B flipped B and E). Clicking a `g1` button with value **1** has **no observed effect** in available data (requires further analysis).
- **g2**: Clicking a `g2` button toggles only the clicked cell, regardless of its prior value (e.g., clicking A flipped A; clicking C flipped C). **No neighbor effects observed** for g2, even when clicked on 1.
- **g3**: Clicking a `g3` button with value **1** flips the clicked cell and its **right** neighbor if it exists (e.g., clicking D flipped D and E; clicking I flipped I only). Clicking a `g3` button with value **0** has **no observed effect** in available data (requires further analysis).

Apply these rules to predict the next board state after a click, respecting boundary clipping and simultaneous updates.


### Reference Material
See [references/transition-rule-evidence.md](references/transition-rule-evidence.md) for detailed glyph rules, including neighbor tables and boundary conditions.


## Validation Checkpoints

1. For **g1**: Confirm that clicking a **0** toggles the cell and its **down** neighbor (e.g., H07 Step 0: B=0 flipped B and E). Note no effect observed for g1=1 in available data.
2. For **g2**: Verify that only the clicked cell toggles (e.g., H05 Step 0: C=0 flipped C only). **No neighbor effects observed** for g2=1.
3. For **g3**: Ensure right-neighbor flipping occurs **only when clicked cell is 1** (e.g., H07 Step 1: D=1 flipped D and E). Note no effect observed for g3=0 in available data.
4. For boundary cases: Clip updates at board edges (e.g., rightmost column has no right neighbor).


## Boundary Handling
Always clip updates at board edges. For example, clicking a corner cell (A, C, G, I) will only affect existing neighbors (e.g., A's right neighbor B, not a non-existent upper neighbor).


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Observed glyph transition patterns and value-dependent behavior
---

## Observed Evidence for Value-Dependent Rules

### g1 Behavior
| Clicked Value | Effect |
|--------------|--------|
| 0 (B in H07-1) | Flip cell + down neighbor (E: 1→0) |
| 0 (F in H07-3) | Flip cell + left (E: 0→1) and down (I: 0→1) neighbors |
| 1 (unobserved) | No effect (requires further analysis) |

### g2 Behavior
| Clicked Value | Effect |
|--------------|--------|
| 0 (A in H05-2) | Flip cell only (A: 0→1) |
| 1 (unobserved) | No effect (requires further analysis) |

### g3 Behavior
| Clicked Value | Effect |
|--------------|--------|
| 1 (D in H07-1) | Flip cell + right neighbor (E: 0→1) |
| 1 (I in H07-3) | Flip cell only (no right neighbor) |
| 0 (unobserved) | No effect (requires further analysis) |

### Additional Notes
- g1's neighbor patterns vary positionally but follow consistent 0/1 conditions
- g2/g3 only show self-flips when clicked on 0 (no neighbor effects observed)
- g3 may flip right neighbor when clicked on 1 (confirmed in H07-1)

