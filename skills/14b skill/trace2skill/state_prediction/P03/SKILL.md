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


### Reference Material
For detailed testing procedures, see [references/glyph-testing-requirements.md](references/glyph-testing-requirements.md) which describes:
- Systematic approaches to test all glyph-state combinations
- How to handle neighbor interactions at board boundaries
- Validation patterns for confirming rule completeness

See also [references/transition-rule-evidence.md](references/transition-rule-evidence.md) for observed transitions and examples.

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.


## Validation Checkpoints
1. **Pre-click value check**: Always verify the clicked cell's value before applying rules (e.g., g1's right-neighbor flip only occurs when clicked value is 1).
2. **Boundary handling**: For edge cells (C, F, I), ensure no out-of-bounds neighbors are processed (e.g., clicking I affects no right neighbor).
3. **Rule specificity**: Apply glyph-specific rules in order of priority: g1 > g2 > g3 if overlapping.
4. **Test all glyph-state combinations**: For each glyph, test both 0 and 1 pre-click states across multiple positions to confirm neighbor interactions and boundary behavior.


## Glyph Transition Rules

### g1
- When a `g1` button is clicked:
  - If the **pre-click value is 1**, flip the **clicked cell and its right neighbor** (if the neighbor exists, e.g., clicking B flips B and C; clicking H flips H and I).
  - If the **pre-click value is 0**, flip **only the clicked cell**.

### g2
- When a `g2` button is clicked:
  - If the **pre-click value is 1**, flip the **clicked cell, its right neighbor, and its down neighbor** (if within bounds, e.g., clicking E flips E, F, and H; clicking F flips F and I).
  - If the **pre-click value is 0**, flip **only the clicked cell**.

### g3
- When a `g3` button is clicked, **always flip only the clicked cell**, regardless of its pre-click value.

**Critical:** Stencils are consistent across positions. Always check the clicked cell's pre-click value (0/1) before applying rules.


## File references/glyph-testing-requirements.md

---
name: glyph-testing-requirements
description: Detailed procedure for comprehensive glyph rule discovery
---

## Glyph Testing Protocol

### 1. State Coverage
For each glyph (g1, g2, g3):
- Create test boards where the glyph appears in both 0 and 1 states
- Ensure at least two positions per glyph are tested (different board locations)

### 2. Neighbor Interaction Validation
Even if initial observations show no neighbor changes:
- Test clicks on edge and corner positions to verify boundary behavior
- Use paired tests: click on 0 and 1 states for each position
- Document whether neighbor changes depend on clicked cell's original state

### 3. Rule Validation Checklist
- [ ] Confirm rule applies to all board positions (including edges)
- [ ] Verify rule works for both 0→1 and 1→0 transitions
- [ ] Test interactions with adjacent cells of all possible states
- [ ] Ensure no unobserved interactions are assumed


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Observed transitions for glyphs g1, g2, g3 with original clicked values and neighbor states.
---

## g1 Evidence
- Clicking B (g1, value 1) flipped B and C (right neighbor). Clicking H (g1, value 0) flipped H only.

## g2 Evidence
- Clicking E (g2, value 1) flipped E, F (right), and H (down). Clicking F (g2, value 1) flipped F and I (down, right is out-of-bounds). Clicking D (g2, value 0) flipped D only.

## g3 Evidence
- Clicking G (g3, value 1) flipped G only. Clicking D (g3, value 1) flipped D only.

