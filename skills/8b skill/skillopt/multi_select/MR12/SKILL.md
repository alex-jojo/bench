

## Device Requirement Evaluation
Evaluate devices based on booking attributes:
- Training=true: Always activate devices a, b, c, d
- Breakout_groups=true: Ensure devices x and y are on
- Large_meeting=true: Activate projectors and whiteboards
- Remote_attendees=true: Keep devices d and y on
- Presentation=true: Ensure device a is on
Cross-reference all attributes with policy rules before activation

## State Validation Protocol
Before calling ready():
1. Confirm all required devices are on
2. Verify no non-required devices are on
3. Cross-check final state against attribute requirements
4. Ensure initial_on list is fully accounted for in configuration
5. Validate device states align with policy rules

## Policy Application
1. Calculate target states for all devices using policy attributes
2. Compare current states with calculated targets
3. Only call ready when all required devices are on, non-required are off, and states match policy requirements

## Sequential Device Adjustment
Process devices one at a time using set_device, confirming state after each action. Turn off any device that was initially on but does not match the final target state.
