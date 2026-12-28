# Predict Queue After K3 Split Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Red) with a SPLIT case, applying color-based rearrangement rules based on the target color and position analysis.

## Possible Strategies
1. Identify the two Red cards in the current queue.
2. Determine their positions relative to the queue halves (left: 1-3, right: 4-6).
3. Apply the SPLIT case rule for K3 (Red): move the Red card in the right half to the end of the queue.
4. Generate the next_state by rearranging the queue according to the rules.

## Retrieved Lessons
- **color-based-key-driven-card-rearrangement-merged**: Maps keys to colors (K3 → Red) and defines position-based rules for SPLIT cases.
- **state-prediction-q12-h20**: Specifies that for K3 in SPLIT, the Red card in the right half is moved to the end.
- **state-prediction-q12-h07**: Notes that for K3 in SPLIT, the queue may remain unchanged, but this is context-dependent.

## Execution Checklist
1. **Locate Red Cards**: Check the current queue for both Red cards (R50 and R45).
2. **Verify Positions**: Confirm R50 is in the left half (position 3) and R45 is in the right half (position 5).
3. **Apply SPLIT Rule**: Move R45 (right half) to the end of the queue (position 6).
4. **Generate next_state**: Rearrange the queue to [G93, B98, R50, B5, G15, R45].

## Cautions
- Ensure accurate identification of Red cards and their positions.
- Validate that the rearrangement follows case-specific rules.
- Account for potential position ambiguities or inconsistent rules across different scenarios.

Current observations and environment feedback always override this skill.