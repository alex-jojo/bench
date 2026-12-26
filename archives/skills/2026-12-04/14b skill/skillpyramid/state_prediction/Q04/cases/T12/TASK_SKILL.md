# Predict Queue After K2 Press (Split Green Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for Q04 instance when pressing K2 (inspecting color G) with SPLIT positional case

## Possible Strategies
Apply key-specific rearrangement rules based on inspected color distribution and positional case (BOTH_LEFT/BOTH_RIGHT/SPLIT). For K2 (G) in SPLIT case, move the right green card to position 1.

## Retrieved Lessons
- **key-color-positional-rearrangement-schema**: Provides general framework for color-based positional rearrangement
- **state-prediction-q04-h05**: Contains specific rules for K2/G interactions (move right green to position 1 in SPLIT case)
- **state-prediction-q04-h02**: Contains positional case handling patterns (e.g., moving rightmost card to front)

## Execution Checklist
1. Identify target color cards for K2 (color G)
   - Current queue: [G45, R64, B95, G34, B37, R89]
   - Green cards: G45 (pos 1), G34 (pos 4)
2. Determine positional case: SPLIT (one green in left half, one in right half)
3. Apply K2's SPLIT-case rule: Move right green card (G34) to position 1
   - Resulting queue: [G34, G45, R64, B95, B37, R89]

## Cautions
- Rearrangement rules may vary between keys/colors
- Positional case classification must be accurate (BOTH_LEFT/BOTH_RIGHT/SPLIT)
- Same key+case combination uses consistent rules across states
- Conflicting rules observed in some trajectories (e.g., state-prediction-q04-h03 suggests different behavior)

Current observations and environment feedback always override this skill.