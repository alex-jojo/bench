

## Check Cell Value Before Clicking
Always verify the current cell's value (0/1) before clicking, as glyph transition rules differ based on pre-click state.

## Apply Changes Based on Original State
When clicking, calculate all resulting changes using the state before any clicks in the current step to ensure simultaneous updates.

## Consider Neighbor Effects
Evaluate how clicked cells affect neighboring cells according to glyph-specific rules to avoid unintended state changes.

## Click Budget and Goal Verification
Track remaining clicks and prioritize actions that maintain sufficient budget for required operations. After completing a sequence, perform explicit goal verification to confirm success.
