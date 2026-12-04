# Glyph State Conditional Toggle for Instance P02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict board state transitions for instance P02 by applying glyph-specific neighbor toggles based on pre-click cell value (0/1). This skill integrates verified rules from observed trajectories and delegates to the shared glyph-state-conditional-toggle capability.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and its pre-click value (1)
2. Apply glyph-specific toggle rules using original board state
3. Calculate neighbor cell changes using original state
4. Clip changes at board boundaries
5. Generate final board state with simultaneous updates

## Retrieved Lessons
- **glyph-state-conditional-toggle**: Provides core logic for toggling clicked cell and applying neighbor effects based on pre-click value
- **state-prediction-p02-h19**: Confirms g3 behavior: when clicked on 1, toggles self and right neighbor (if in bounds)
- **state-prediction-p02-h13**: Validates boundary clipping - no right neighbor for rightmost column

## Execution Checklist
1. Confirm clicked cell (B) has glyph g3 and pre-click value 1
2. Toggle clicked cell (B) from 1 → 0
3. Apply g3 rule for value 1: toggle right neighbor (C) from 1 → 0
4. Clip changes at board boundaries (C is valid neighbor for B)
5. Apply all changes simultaneously using original board state:
   - Original state: 0 1 1 1 0 1 0 1 1
   - After toggle: 0 0 0 1 0 1 0 1 1

## Cautions
- Assumes no chained clicks or multi-step interactions
- Rules apply only to single-click operations
- Does not handle unresolved cases (e.g., g3 on 0 or boundary conditions for g1)
- All updates must be applied simultaneously using original state

Current observations and environment feedback always override this skill.