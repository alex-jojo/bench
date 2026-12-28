# Key-Driven Queue Rearrangement for K3 (Blue) in SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Blue) with a SPLIT case, rearranging the two Blue cards across the queue halves.

## Possible Strategies
1. Identify the positions of the two Blue cards in the current queue.
2. Apply the SPLIT rule for K3: move the left Blue card to position 2 and the right Blue card to position 5.
3. Generate the next state queue by rearranging the cards according to the rule.

## Retrieved Lessons
- **state-prediction-q11-h07**: SPLIT rule for K3 moves the left Blue card to position 2 and the right Blue card to position 5.
- **key-driven-queue-rearrangement-system**: Framework for applying color-specific rules based on positional cases.

## Execution Checklist
1. **Identify Blue cards**: Locate both Blue cards in the current queue.
   - Current queue: B39 (position 1), G5 (2), R58 (3), R87 (4), B87 (5), G48 (6).
   - Blue cards: B39 (position 1) and B87 (position 5).

2. **Apply SPLIT rule for K3**:
   - Move the left Blue card (B39 at position 1) to position 2.
   - Move the right Blue card (B87 at position 5) to position 5 (no change).

3. **Generate next state**:
   - New queue: [G5, B39, R58, R87, B87, G48].

## Cautions
- Assumes consistent split case application.
- May fail if initial positions are misidentified.
- The rule for SPLIT in K3 is based on trajectory H07 and may differ from other cases.