

For each device, evaluate required state based on booking attributes (training, breakout_groups, etc.) and set accordingly.

Set devices one at a time, checking the on-list after each action to ensure correct state.

Before calling ready, verify final on-list matches target state exactly.

Always call ready() at the end after all required devices are set to their target states.
