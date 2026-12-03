# Track Map Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track configuration after a button press and classify the connectivity state of the inspection pair.

## Possible Strategies
1. Verify the inspection pair assignment for the button (K1 → AB)
2. Confirm the current track presence/absence for the pair (AB exists)
3. Apply the button's track toggle effect (remove AB)
4. Evaluate resulting connectivity state for the pair

## Retrieved Lessons
- Use deterministic toggle behavior for K1 (removes AB)
- Check for indirect routes after track removal
- Classify as indirect if no direct track exists but indirect routes are available

## Execution Checklist
- Confirm K1 is assigned to AB pair
- Verify AB track exists in current state
- Remove AB track after button press
- Check if A and B are connected through other tracks (AC/BC, AD/BD, AE/BE)
- Classify as indirect if indirect routes exist

## Cautions
- Assumes deterministic toggle behavior for K1
- Requires accurate initial track state verification
- Does not account for indirect connections formed by other tracks
- Environment feedback may reveal additional constraints