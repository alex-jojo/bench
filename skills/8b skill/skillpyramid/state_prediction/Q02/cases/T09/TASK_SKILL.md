# Predict K3 Rearrangement Based on Color-Position Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when both target cards (color R) are in the left half (positions 1-3) using predefined rearrangement rules.

## Possible Strategies
1. Confirm K3 inspects color R (from inspection_colors)
2. Verify both R cards are in left half (positions 1-3)
3. Apply K3/BOTH_LEFT rule: swap R cards with right half positions
4. Generate next_state by reordering cards according to rule

## Retrieved Lessons
- **K3/BOTH_LEFT Rule**: Swap R cards with right half positions (positions 4-6)
- **Position Mapping**: Original queue [B39, R13, R6, B77, G30, G46] has R at positions 2 and 3
- **Right Half Positions**: Positions 4 (B77), 5 (G30), 6 (G46)

## Execution Checklist
1. **Verify Color Assignment**: Confirm K3 inspects color R (from inspection_colors)
2. **Position Check**: Confirm both R cards are in left half (positions 2 and 3)
3. **Apply Rule**: Swap R cards (positions 2 and 3) with right half positions 4 and 5
   - New positions: R13 → 4, R6 → 5
   - Move B77 → 2, G30 → 3
4. **Generate Next State**: [B39, B77, G30, R13, R6, G46]

## Cautions
- Assumes consistent rule application for K3/BOTH_LEFT
- Requires valid position case verification before application
- Action consumes budget even if queue appears unchanged

Current observations and environment feedback always override this skill.