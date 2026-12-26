# Predict Queue After K2 Press with SPLIT Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (G) in a SPLIT configuration by relocating the right card of the inspected color to the left half.

## Possible Strategies
1. Confirm the SPLIT case for inspected color G (one card in left half, one in right half).
2. Identify the right card of G (G85 at position 4).
3. Execute the right-to-left relocation per the split-case rule, moving G85 to the left half while preserving the left card's position (G50 at position 3).

## Retrieved Lessons
- **split-case-right-to-left**: Moves the right card of the inspected color from the right half to the left half during SPLIT configuration.
- **state-prediction-q04-h04**: SPLIT case rearrangement protocol delegates to `split-case-right-to-left` to move the right card to the left half.
- **state-prediction-q04-h02**: K2 handling in SPLIT cases delegates to the shared skill for left-half relocation.

## Execution Checklist
- **Verify SPLIT case**: Confirm one G card in left half (G50 at position 3) and one in right half (G85 at position 4).
- **Identify right card**: Locate G85 at position 4.
- **Relocate right card**: Move G85 to the left half (position 3), preserving G50's original position.
- **Adjust queue**: Resulting queue: [B9, R90, G85, G50, R75, B45].

## Cautions
- Assumes consistent behavior for SPLIT cases; verify the right card moves to the left half without altering the left card's position.
- Requires valid SPLIT case verification; does not handle BOTH_LEFT or BOTH_RIGHT configurations.