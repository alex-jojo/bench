---
name: state-prediction-p12-h15
description: |
  Skill: State Transition Rules for Glyphs g1, g2, and g3 (with cell-flip reuse)
---

# State Transition Rules for Glyphs g1, g2, and g3

## Purpose
Define glyph-specific neighbor update rules after delegating the universal cell-flip operation to a shared atomic skill.

## When to Use
After clicking any glyph (g1/g2/g3) when the board state requires applying glyph-specific neighbor effects following the base cell-flip.

## Inputs / Expected Context
- Current value of the clicked cell (0 or 1)
- Original board state before any clicks
- Glyph type of the clicked cell (g1/g2/g3)

## Workflow
1. [reuse skill: cell-value-flip | when: cell is clicked | provides: toggle clicked cell value]
2. For **g1**: If clicked cell was 0 before flip, apply right/down neighbor updates
3. For **g2**: If clicked cell was 1 before flip, apply uncertain self/right neighbor update (requires further testing)
4. For **g3**: Always apply self-only update after flip

## Verification
Confirm:
- Clicked cell value was toggled via reuse reference
- Neighbor updates match glyph-specific rules using original pre-click state
- No unintended changes beyond specified patterns

## Constraints / Guardrails
- Neighbor rules depend on original pre-click state
- g2's right/self update ambiguity remains unresolved
- Only affects cells explicitly named in rules
- Applied simultaneously using original board state

## Output
Board state with:
- Clicked cell value toggled
- Glyph-specific neighbor updates applied
