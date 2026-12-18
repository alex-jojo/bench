# Predict K3 Split Color B Queue

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when the color B cards are in a split case (one in left half, one in right half).

## Possible Strategies
1. Identify the positions of both B cards in the current queue.
2. Apply the split-case rearrangement rule for K3 to move the left B card to position 5.
3. Generate the new queue state by reordering the cards according to the rule.

## Retrieved Lessons
- **K3 Split Case Rule**: For a split case (one B card in left half, one in right half), the left B card is moved to position 5. This is derived from observed patterns in trajectory H16 and H10 where K3 presses in split cases resulted in the left B card being relocated to position 5.

## Execution Checklist
- **Confirm B Card Positions**: Verify the current positions of B cards in the queue. For the given queue `["R90", "B63", "G42", "R75", "G83", "B60"]`, B63 is in position 2 (left half) and B60 is in position 6 (right half), satisfying the split case.
- **Apply K3 Split Rule**: Move the left B card (B63 at position 2) to position 5. This involves shifting cards in positions 3-5 to the left to make space for B63 at position 5.
- **Generate New Queue**: Construct the new queue by placing B63 at position 5 and adjusting the other cards accordingly.

## Cautions
- Assumes consistent rule application for K3 in split cases. If the environment behaves differently, the rule may need adjustment.
- Accurate initial position detection is critical for correct application of the rule.
- The rule is based on observed patterns and may not account for edge cases or alternative interpretations.

Current observations and environment feedback always override this skill.