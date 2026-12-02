# Predict Board After g2 Click Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 1, applying transition rules that toggle the clicked cell and preserve neighbors.

## Possible Strategies
1. Verify the clicked cell (C) is g2 with value 1
2. Apply g2 toggle transition rule using original board state
3. Calculate neighbor cell modifications based on clicked cell's pre-click value
4. Generate new board state with simultaneous updates

## Retrieved Lessons
- **state-prediction-p05-g2-toggle**: Use atomic g2 toggle operation regardless of current value
- **state-prediction-p05-h12**: Apply transition rules with g2 toggle delegation
- **state-prediction-p05-h07**: Consider row/column context for neighbor calculations

## Execution Checklist
- Confirm clicked cell is g2 (glyph type) and value 1
- Apply g2 toggle rule: flip clicked cell's value (1 → 0)
- Preserve all other cells unchanged
- Verify no unintended modifications to neighboring cells
- Ensure simultaneous updates use original board state

## Cautions
- Value-dependent neighbor effects require using pre-click state
- Simultaneous updates must use original board state
- Clip at boundaries for edge cells
- No chained interactions or delayed effects

Current observations and environment feedback always override this skill.