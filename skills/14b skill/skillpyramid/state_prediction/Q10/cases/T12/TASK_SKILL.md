# Key-Driven Color Configuration Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for card queue rearrangement in instance Q10, using key-specific rules triggered by the spatial configuration of inspected color cards.

## Possible Strategies
1. Use inspection_colors to map K2 → B (blue)
2. Identify blue cards in current queue: B96 (pos 2) and B50 (pos 5)
3. Classify spatial case as SPLIT (positions 2 and 5)
4. Apply instance-specific rule from state-prediction-q10-h04: K2 with SPLIT case leaves queue unchanged

## Retrieved Lessons
- From state-prediction-q10-h04: K2 (B) in SPLIT configuration results in no change to queue
- From state-prediction-q10-h09: Confirms SPLIT configuration detection depends on exact position boundaries (1-3 vs 4-6)
- From key-driven-color-configuration-rearrangement: Emphasizes consistent rule application for same key/configuration pairs

## Execution Checklist
1. Validate key-color mapping: K2 → B
2. Locate blue cards in queue: B96 (pos 2), B50 (pos 5)
3. Classify case: SPLIT (positions 2 and 5)
4. Apply rule: No change to queue for K2/SPLIT in Q10 instance

## Cautions
- Rules are instance-specific; other instances may have different configurations
- Position boundaries are strict: positions 1-3 = left, 4-6 = right
- Always verify against instance-specific rules (e.g., state-prediction-q10-h04)

Current observations and environment feedback always override this skill.