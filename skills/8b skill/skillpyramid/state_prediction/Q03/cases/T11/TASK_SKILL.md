# Predict K3 Split B Queue Transformation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when color B is in a split position case (one card in left half, one in right half).

## Possible Strategies
1. Identify B card positions in the current queue
2. Confirm split case (one B in left half, one in right half)
3. Apply K3's split case rearrangement rule: move both B cards left by one position
4. Predict resulting queue configuration

## Retrieved Lessons
- **state-prediction-q03-h19**: For K3 split case, both B cards move left by one position. Example: B at positions 3 and 5 → B moves to 2 and 4.
- **state-prediction-q03-h04**: For K3 split case, both B cards move left by one position. Example: B at positions 3 and 6 → B moves to 2 and 5.
- **color-driven-positional-rearrangement**: Split case rule for B with K3 is to move left card further left while preserving right card's position.

## Execution Checklist
1. **Identify B positions**: Current queue has B55 (position 3) and B12 (position 6) → split case confirmed
2. **Apply movement rule**: Move B55 left to position 2, move B12 left to position 5
3. **Construct new queue**:
   - Position 1: R27 (unchanged)
   - Position 2: B55 (from position 3)
   - Position 3: G45 (unchanged)
   - Position 4: R55 (unchanged)
   - Position 5: B12 (from position 6)
   - Position 6: G99 (unchanged)

## Cautions
- Assumes consistent movement rule for K3/B split cases based on observed patterns
- Verify that no other rules (e.g., both-left/right) apply in this configuration
- Ensure the same key and case use identical rearrangement logic as per problem constraints

Current observations and environment feedback always override this skill.