# Card Queue Rearrangement for K1 (BOTH_RIGHT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (inspection color B) when both blue cards are in the right half (positions 4-6).

## Possible Strategies
1. Identify the two blue cards in the current queue
2. Confirm they are in positions 4-6 (BOTH_RIGHT)
3. Apply the K1-specific rearrangement rule for BOTH_RIGHT branch
4. Generate the new queue state based on the rule

## Retrieved Lessons
- From "card-position-rearrangement": Branch type determination is critical for correct rule application
- From "state-prediction-q12-h03": K1's rearrangement rules are defined in the rule table, with specific patterns for different branches

## Execution Checklist
1. [Current Queue] R71 G22 G45 R7 B78 B55
2. [Inspection Color] B (from K1)
3. [Branch Type] BOTH_RIGHT (blue cards at positions 5 and 6)
4. [Apply Rule] For K1/BOTH_RIGHT, swap positions 1 ↔ 6 (based on pattern from K3/BOTH_RIGHT in retrieved skills)
5. [New Queue] B55 G22 G45 R7 B78 R71

## Cautions
- Rule for K1/BOTH_RIGHT is inferred from pattern in retrieved skills (K3/BOTH_RIGHT uses 1↔6 swap)
- No explicit rule table provided in current context
- Assumes consistent rule patterns across keys despite different colors

Current observations and environment feedback always override this skill.