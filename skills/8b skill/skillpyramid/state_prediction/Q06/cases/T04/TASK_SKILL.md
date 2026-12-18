# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 with both B cards in the right half positions.

## Possible Strategies
1. Identify B card positions in the current queue
2. Apply BOTH_RIGHT rearrangement rule for K2
3. Generate next_state by reordering cards according to the rule

## Retrieved Lessons
- Both B cards (B93 and B70) are already in positions 4 and 6 (right half)
- Pressing K2 with BOTH_RIGHT case will move one B card to position 2 and the other to position 5
- The same action may have different effects in different states, but current configuration requires specific movement

## Execution Checklist
- Verify B card positions: B93 (pos4), B70 (pos6)
- Confirm BOTH_RIGHT case applies to right half (positions 4-6)
- Apply rule: move B93 to position 2 and B70 to position 5

## Cautions
- Assumes rule table behavior; actual effects may vary with different states
- Pressing K2 costs 1 action regardless of queue change
- Current observation shows need for specific card movement

Current observations and environment feedback always override this skill.