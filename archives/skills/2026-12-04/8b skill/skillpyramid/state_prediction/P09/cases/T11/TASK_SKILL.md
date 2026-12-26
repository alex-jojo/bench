# Glyph-Specific Toggle Rules for P09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after applying g1 toggle rules to a clicked cell with pre-click value 0 in a 3x3 grid.

## Possible Strategies
1. Verify the clicked cell (D) has pre-click value 0
2. Apply g1 toggle rules for 0 state: toggle itself, right (E), and down (G)
3. Maintain original board state for simultaneous updates
4. Clip boundary interactions to valid cell ranges

## Retrieved Lessons
- Use g1's 0-state rule: toggle self, right, and down neighbors
- Validate boundary handling for edge cells (D's down neighbor is G, right is E)
- Apply changes simultaneously using original board state

## Execution Checklist
- Confirm clicked cell D has value 0 (pre-click state)
- Toggle D (0→1), E (1→0), G (0→1)
- Leave other cells unchanged
- Output new state: 1 0 1 1 0 1 1 1 1

## Cautions
- Ensure all updates use the original board state
- Verify g1's 0-state rule applies correctly to D's position
- No cascading effects from chained clicks