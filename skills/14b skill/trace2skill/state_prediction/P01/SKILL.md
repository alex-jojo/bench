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

- Transition rules for each glyph depend on the clicked cell's initial value (0/1). For example, g2 may flip only itself when clicked as 0, but itself and right neighbor when clicked as 1 (if applicable).

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.


## Exploration Strategy
- **Mandate glyph diversity**: Ensure clicks include all visible glyphs (g1, g2, g3) to observe their unique behaviors.
- **Check for unobserved glyphs**: If a glyph type (e.g., g3) was never clicked, explicitly note this as a missing data point in your rule inference.
- **Prioritize boundary testing**: For glyphs near edges, verify how rules clip at board boundaries (e.g., clicking corner cells).


## Validation Checkpoints
1. Verify the clicked cell's original value (0/1) before applying any rule.
2. Clip updates at board boundaries (do not flip non-existent cells).
3. Apply changes simultaneously using the original board state.
4. Confirm no chained clicks are triggered by this action.
5. For g3, explicitly check if the left/down neighbor exists (e.g., column 1 has no left neighbor).
6. For g2, ensure the right neighbor exists before flipping.


## Glyph Transition Rules

### g1
- Always flips the clicked cell (0→1 or 1→0), regardless of its original value. No neighbor effects observed in recorded attempts.

### g2
- **Click on 0**: No change to the clicked cell. (Observed in H11-Step5 when F=1 was clicked; no evidence for 0)
- **Click on 1**: Flips the clicked cell (1→0) and its **right neighbor** (if in-bounds). Example: H11-Step6 (G=1 clicked, flipped G and H).

### g3
- **Click on 0**: Flips the clicked cell (0→1). No neighbor effects. (Observed in H11-Step1 and H11-Step3)
- **Click on 1**: Flips the clicked cell (1→0) and one directional neighbor based on column:
  - **Column 1**: Flips self and **down** neighbor (e.g., H11-Step4: D=1 clicked flipped D and E).
  - **Column 2**: Uncertain; requires more evidence.
  - **Column 3**: Flips self and **left** neighbor (e.g., H11-Step2: C=1 clicked flipped C and B).

**Boundary Handling**: Neighbor flips are clipped at board edges. For example, clicking I (column 3) would not flip a right neighbor.

- [g3-uncertainty](references/g3-uncertainty.md)

- [transition-rule-evidence](references/transition-rule-evidence.md)


## File references/g3-uncertainty.md

---
name: g3-uncertainty
description: Documented uncertainty in g3's transition rule for 1s
---

## g3 Rule Uncertainty

The observed training data contains no examples of clicking a g3 cell with value 1. All recorded g3 interactions involved cells with value 0, which only flipped the clicked cell itself. The rule for g3 when clicking a 1 is unknown and requires further observation. This uncertainty must be explicitly acknowledged in predictions involving g3 cells with value 1.

## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Observed glyph behavior from error records
---

## Glyph Rule Evidence

### g1 (buttons A, H, I)
- Always flips the clicked cell regardless of its initial value (0→1 or 1→0).
- No neighbor interactions observed in recorded attempts.

### g3 (buttons B, C, D)
- Clicking 0 flips only the clicked cell.
- Clicking 1 flips the clicked cell and one directional neighbor (column-dependent: down for column 1, left for column 3; column 2 uncertain).

### g2 (button G)
- Clicking 0 has no effect.
- Clicking 1 flips the clicked cell and its right neighbor (if in-bounds).

