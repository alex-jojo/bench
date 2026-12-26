# Key-Press Queue Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Card-queue-state-prediction: Determine the final queue configuration after pressing a key based on the inspected color's spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT).

## Possible Strategies
Apply the key-specific rearrangement rule for the detected configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT). For K3 (R) with BOTH_LEFT, shift both red cards right by one position, displacing the card at position 4 to position 3.

## Retrieved Lessons
- **key-driven-color-configuration-rearrangement**: Framework for color-based queue rearrangement using key-specific rules.
- **state-prediction-q10-h04**: Confirmed rule for K3 (R) - BOTH_LEFT: shift both red cards right by one position.
- **state-prediction-q10-h10**: Additional rule for K3 (R) - BOTH_LEFT: move first red card to position 6 and second to position 2 (conflict with h04, but h04 is prioritized here).

## Execution Checklist
1. **Identify Target Color Cards**: Locate both red cards (R30, R17) in the current queue.
2. **Classify Position Case**: Confirm both red cards are in positions 1-3 (BOTH_LEFT).
3. **Apply Key-Specific Rule**: For K3 (R) - BOTH_LEFT, shift both red cards right by one position (positions 2→3, 3→4), displacing the card at position 4 (B53) to position 3.
4. **Generate New Queue State**: Update the queue with the rearranged positions.

## Cautions
- Rule application depends on explicit key/configuration mappings; ensure the correct rule is used for K3-BOTH_LEFT.
- Position case classification must be accurate (both cards in positions 1-3).
- Conflicting rules exist for K3-BOTH_LEFT (h04 vs. h10); prioritize h04's shift-right rule unless evidence suggests otherwise.

Current observations and environment feedback always override this skill.