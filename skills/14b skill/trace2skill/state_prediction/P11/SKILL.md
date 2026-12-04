# Complete skill directory

## File SKILL.md

---
name: p11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-Specific Transition Rules

- **g1**: When clicked on 0, toggles the clicked cell and the cell **below** (if within bounds). When clicked on 1, toggles the clicked cell and the cell **above** (if within bounds). Example: Clicking F (g1=1) toggles F and C (cell above), but clipping at top boundary if needed.

- **g2**: Clicking toggles **only the clicked cell** (0 ↔ 1), with no neighbor effects. Example: Clicking D (g2=0) toggles D to 1, with no changes to other cells.

- **g3**: When clicked on 0, toggles the clicked cell and the cell **to the right** (if within bounds). When clicked on 1, toggles **only the clicked cell**. Example: Clicking H (g3=0) toggles H and I (right), but clicking H (g3=1) toggles only H.

### Critical Checks
1. Always verify the clicked cell's pre-click value (0/1) before applying transitions.
2. Clip changes at board boundaries (e.g., no cell above row 1 or right of column 3).
3. Cross-reference the goal state to ensure toggling aligns with required outcomes (e.g., if D is 0 and needs to be 1, click it if it's g2).

### Application Strategy
- **Isolate changes** using g3 on 0 (toggles right) for precise corrections.
- **Target neighbors** with g1 when multiple cells need alignment in one action.
- **Prioritize 0-value cells** for goals requiring 1s (e.g., click g2/g3 cells with 0 first).

See [transition-rules-examples.md](references/transition-rules-examples.md) for detailed glyph behavior examples and unexplored cases.

See [transition-rule-evidence.md](references/transition-rule-evidence.md) for examples of these rules in action.


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Examples of glyph transition rules in action
---

## Observed Rule Applications

### g1 Example
- **Step 4**: Clicking F (g1=1) toggles F (1→0) and C (0→1)
- **Step 5**: Clicking C (g1=1) toggles C (1→0) and B (0→1)

### g2 Example
- **Step 4**: Clicking D (g2=0) toggles D (0→1)

### g3 Example
- **Step 2**: Clicking H (g3=0) toggles H (0→1) and I (0→1)
- **Step 3**: Clicking H (g3=1) toggles H (1→0)

## File references/transition-rules-examples.md

---
name: transition-rules-examples
description: Observed and hypothesized glyph behaviors
---

## Glyph Transition Evidence

### g1 (observed)
- Clicking F (g1=1) toggles F and C (above) in step 4/5.
- Clicking B (g1=0) toggles B and F (below) in step 1.

### g2 (observed)
- Clicking D (g2=0) toggles D to 1 (step 4) with no neighbor effects.

### g3 (observed)
- Clicking H (g3=0) toggles H and I (right) in step 2.
- Clicking H (g3=1) toggles only H in step 3.

## Neighbor Effects
- g1 toggles below (0) or above (1), g3 toggles right (0). All changes clipped at board boundaries.

