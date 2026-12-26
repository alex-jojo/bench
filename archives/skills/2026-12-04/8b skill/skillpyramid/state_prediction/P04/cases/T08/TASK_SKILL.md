# Glyph Transition Rule Application for P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a g2 glyph cell with value 0 using state-dependent neighbor toggling and boundary clipping rules.

## Possible Strategies
1. Verify the clicked cell's glyph (g2) and value (0) from the board state
2. Apply g2 transition rule for 0 value: toggle cell and left neighbor
3. Calculate neighbor positions considering board boundaries
4. Simultaneously update cells using original board state values

## Retrieved Lessons
- Use unified transition rules for glyphs g1/g2/g3 with state-dependent neighbor toggling and boundary clipping
- Apply rules strictly based on cell value before clicking
- Clip updates at board boundaries when neighbors are out of bounds
- Maintain simultaneous state updates using original board values

## Execution Checklist
- Confirm clicked cell (B) has glyph g2 and value 0
- Calculate left neighbor (A) for g2 value 0 rule
- Toggle cell B (0 → 1) and left neighbor A (1 → 0) using original values
- Verify boundary validity for neighbor A (within bounds)
- Apply changes simultaneously to all cells
- Output updated board state: 011101010

## Cautions
- Ensure strict adherence to value-dependent rules for g2
- Validate neighbor positions against board boundaries
- Maintain simultaneous updates using original state values
- Do not apply chained clicks or additional rules
Current observations and environment feedback always override this skill.