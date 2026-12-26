# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (inspection color B) when both blue cards are in the right half (positions 4-6)

## Possible Strategies
Apply the observed K2-BOTH_RIGHT rule from Q09-H13 trajectory: when both blue cards are in positions 4-6, pressing K2 triggers a left rotation of the first three cards.

## Retrieved Lessons
- "swap-cards-across-halves-based-on-color-position" provides the core mechanism for detecting card positions and initiating repositioning
- "state-prediction-q09-h13" documents the K2-BOTH_RIGHT rule where first three cards rotate left (pos1→pos2→pos3→pos1)
- "state-prediction-q09-h04" confirms K2-BOTH_RIGHT is an unobserved case requiring rule application

## Execution Checklist
1. Confirm blue cards are in positions 4-6 (B26 at 5, B74 at 6)
2. Identify first three cards: R62 (1), G76 (2), R55 (3)
3. Apply K2-BOTH_RIGHT rule: rotate first three cards left
   - New position 1: R55 (original pos3)
   - New position 2: R62 (original pos1)
   - New position 3: G76 (original pos2)
4. Maintain positions 4-6 unchanged: G20, B26, B74

## Cautions
- This rule is based on Q09-H13 trajectory evidence only
- Unobserved cases (e.g., different blue card positions) require new validation
- Single action budget limits to one transformation

Current observations and environment feedback always override this skill.