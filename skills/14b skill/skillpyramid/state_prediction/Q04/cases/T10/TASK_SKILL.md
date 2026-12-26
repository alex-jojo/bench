# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for card queue transformations based on key press, inspected color, and position case (BOTH_LEFT, SPLIT, BOTH_RIGHT).

## Possible Strategies
1. Identify the inspected color based on the key (K1: R, K2: G, K3: B)
2. Locate both cards of the inspected color in the queue
3. Determine the position case (BOTH_LEFT, SPLIT, BOTH_RIGHT)
4. Apply the key-specific rearrangement rule for the identified case
5. Compute the new queue state based on the rule

## Retrieved Lessons
- From **state-prediction-q04-h20**: K2 (G) in SPLIT case swaps positions 3 ↔ 6
- From **state-prediction-q04-h08**: K2 (G) in SPLIT case swaps the left G card (position 3) with the rightmost card (position 6)
- From **key-color-branch-rearrangement-pattern**: Structural framework for conditional permutations based on key, color, and branch

## Execution Checklist
1. Confirm the key press (K2) and its associated inspected color (G)
2. Locate both G cards in the queue:
   - Current queue: [B9, R90, G50, G85, R75, B45]
   - G cards at positions 3 (G50) and 4 (G85)
3. Determine position case:
   - Position 3 (left half) and position 4 (right half) → SPLIT
4. Apply K2/G/SPLIT rule:
   - Swap positions 3 and 6 (from **state-prediction-q04-h20**)
   - Before swap: positions 3 = G50, position 6 = B45
   - After swap: positions 3 = B45, position 6 = G50
5. Compute new queue:
   - [B9, R90, B45, G85, R75, G50]

## Cautions
- Rules are instance-specific and may vary between different queue configurations
- Avoid assuming rules for unobserved cases (e.g., K2/G/BOTH_RIGHT)
- Always validate against observed evidence for the current instance (Q04)

Current observations and environment feedback always override this skill.