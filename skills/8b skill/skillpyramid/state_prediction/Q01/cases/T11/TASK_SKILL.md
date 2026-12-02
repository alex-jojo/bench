# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 (color G) in a split positional case.

## Possible Strategies
1. Identify the positions of both G cards in the current queue.
2. Confirm the split case (one card in positions 1–3, one in 4–6).
3. Apply the rearrangement rule for K3 in split cases: move the right G card to the end of the queue.
4. Reconstruct the queue state after the press.

## Retrieved Lessons
- **K3 (G) in split case**: Move the right G card to the end of the queue (position 6), leaving the left G card in its original position. This aligns with examples in `state-prediction-q01-h17` and `state-prediction-q01-h13`.
- **Consistent behavior**: The same key and case (K3 + split) use the same rule across scenarios.

## Execution Checklist
- **Step 1**: Locate both G cards in the current queue.  
  - Current queue: `["R3", "B10", "G18", "R17", "G56", "B46"]`  
  - G18 is in position 3 (left half), G56 is in position 5 (right half) → **Split case confirmed**.
- **Step 2**: Apply K3's split rule.  
  - Move the right G card (G56 in position 5) to the end (position 6).  
  - The left G card (G18 in position 3) remains unchanged.
- **Step 3**: Reconstruct the queue.  
  - New queue: `["R3", "B10", "G18", "R17", "B46", "G56"]`.

## Cautions
- Assumes the split case rule for K3 is consistent with observed patterns.  
- No action space commands are available for direct manipulation; this is a purely predictive skill.  
- If the environment behavior differs, update the rule based on new observations.