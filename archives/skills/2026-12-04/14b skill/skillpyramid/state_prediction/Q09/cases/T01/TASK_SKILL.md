# Predict Queue After Color Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a key (K1/K2/K3) that inspects a specific color, based on the spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) of that color's cards.

## Possible Strategies
1. Locate both cards of the inspection color in the queue
2. Determine their spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT)
3. Apply the instance-specific rearrangement rule for the detected configuration
4. Compute the resulting queue state based on observed patterns

## Retrieved Lessons
- **swap-cards-across-halves-based-on-color-position**: Provides core logic for repositioning cards between queue halves based on color distribution
- **state-prediction-q09-h13**: Demonstrates K2 (B) behavior for SPLIT case (swap left blue card with position 5)
- **state-prediction-q09-h04**: Confirms K2 (B) SPLIT rule moves left blue card to right half

## Execution Checklist
1. Identify inspection color (K2 → B)
2. Locate both blue cards in current queue: B50 (pos 2), B63 (pos 5)
3. Determine position case: SPLIT (one in left half [1-3], one in right half [4-6])
4. Apply K2 SPLIT rule: Swap left blue card (B50 at pos 2) with position 5
5. Compute new queue: [R83, B63, G45, R58, B50, G19]

## Cautions
- Rules may vary by instance; rely on documented patterns
- Position case determination must be precise
- Budget constraints require minimal actions
- Untested configurations (e.g., B cards in positions 3 and 4) remain unknown

Current observations and environment feedback always override this skill.