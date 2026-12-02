

Always apply state changes using the original board configuration from before any clicks in the step.

## Cell State Verification
Always check the current value (0/1) of a cell before clicking, as transition rules vary based on pre-click state. Verify neighboring cells' states when glyph behavior depends on context.

Check the clicked cell's value (0/1) before applying transition rules for same-glyph buttons.

## Strategic Click Management
Calculate required clicks before starting. Prioritize glyphs with documented transition rules and optimize click sequences to match goal states within remaining actions.
