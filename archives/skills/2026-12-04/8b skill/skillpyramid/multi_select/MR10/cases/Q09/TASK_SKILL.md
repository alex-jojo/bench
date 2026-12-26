# Configure Training and Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for training sessions with large meetings by activating required devices and deactivating others based on policy rules.

## Possible Strategies
1. Turn off devices c, f, and y (initially on) as per large_meeting and remote_attendees rules
2. Turn on devices a and d (initially off) for training and large_meeting requirements
3. Verify all required devices are on and others are off before calling ready()

## Retrieved Lessons
- From multi-select-mr10-r11: When training and large_meeting are true, turn off c/f/y and turn on a/d/e
- From activate-a-b-deactivate-y: Ensure a and b are on, y is off (though breakout_groups is false here)
- From configure-training-breakout-groups: Training requires specific device states even without breakout_groups

## Execution Checklist
- Check current device states: c, e, f, y are on
- Turn off device c if on (initially on)
- Turn off device f if on (initially on)
- Turn off device y if on (initially on)
- Turn on device a if off
- Turn on device d if off
- Confirm all required devices (a, d, e) are on
- Confirm all other devices (c, f, y) are off
- Call ready() when all conditions are met

## Cautions
- Policy depends on exact attribute combinations (training + large_meeting)
- Initial device states may already match requirements
- Action_space limitations require abstract operations without specific commands
- Verify all devices in the final on-list match the target state

Current observations and environment feedback always override this skill.