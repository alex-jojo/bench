# Key Press Rearrangement Rules Based on Color and Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with case BOTH_LEFT, focusing on reversing the order of the two Red cards.

## Possible Strategies
1. Map K2 to Red (inspection color)
2. Identify Red cards in current queue: R98 (pos 1), R89 (pos 2)
3. Confirm case: BOTH_LEFT (both in positions 1-3)
4. Apply reversal rule: swap Red cards' order

## Retrieved Lessons
- **K2 (Red)** always reverses the order of the two Red cards (state-prediction-q05-h14)
- Case designation (BOTH_LEFT) determines initial positioning but not reversal effect (framework cautions)
- Reversal applies regardless of case (h14 confirms consistent reversal pattern)

## Execution Checklist
1. Confirm inspection color for K2: Red
2. Locate both Red cards in queue: positions 1 and 2
3. Verify case: BOTH_LEFT (positions 1-3)
4. Swap Red cards' order: R89 → pos 1, R98 → pos 2
5. Preserve other cards: B55 (pos 3), G41 (pos 4), B65 (pos 5), G27 (pos 6)

## Cautions
- Reversal applies to all cases, not just BOTH_LEFT
- Case designation only affects initial positioning, not reversal logic
- Always verify card positions before applying reversal
- Current observations override skill rules

Current observations and environment feedback always override this skill.