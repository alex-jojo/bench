# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply K2's rearrangement rule for SPLIT case to determine the queue state after pressing K2.

## Possible Strategies
1. Identify Red card positions in the current queue
2. Apply SPLIT case rule (swap cards between halves)
3. Generate new queue state based on rearrangement

## Retrieved Lessons
- For K2 (Red) with SPLIT case: Swap Red cards between left (positions 1-3) and right (positions 4-6) halves

## Execution Checklist
- Confirm current queue: R47 (pos1), G50 (pos2), G67 (pos3), R62 (pos4), B53 (pos5), B54 (pos6)
- Identify Red cards: R47 (left half), R62 (right half)
- Apply SPLIT rule: Swap positions 1 ↔ 4
- New queue: R62, G50, G67, R47, B53, B54

## Cautions
- Assumes rule swaps Red cards between halves; verify with environment feedback
- Requires exact position mapping; no partial swaps
- Current observations always override this skill