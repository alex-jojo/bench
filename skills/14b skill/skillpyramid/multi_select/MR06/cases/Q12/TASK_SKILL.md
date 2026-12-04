# Meeting Room Configuration for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Ensure the room is configured for remote attendees using policy rules and attribute-based device configurations.

## Possible Strategies
1. Evaluate booking attributes (remote_attendees, breakout_groups, etc.)
2. Apply attribute-specific device configuration rules from retrieved skills
3. Verify device states match required policy for remote sessions
4. Confirm readiness with ready() when all conditions are met

## Retrieved Lessons
- breakout-group-device-configuration: Provides foundational logic for attribute-based device configuration, though not directly applicable when breakout_groups is false
- multi-select-mr06-r06: Demonstrates handling of remote_attendees attribute with conditional breakout group delegation
- multi-select-mr06-r10: Shows how to apply attribute-specific rules for training and remote attendees
- multi-select-mr06-r13: Illustrates verification of final device states against expected on/off lists

## Execution Checklist
1. Verify current booking attributes: remote_attendees=true, breakout_groups=false
2. Check if any attribute-specific rules apply for remote_attendees (presentation, training, etc.)
3. Apply configuration rules from retrieved skills:
   - If breakout_groups is false, check for rules requiring specific device states
   - Ensure devices necessary for remote sessions (e.g., d) remain on
   - Ensure non-required devices (e.g., x, y) are off
4. Confirm all required devices are on and prohibited devices are off
5. Call ready() when target state is achieved

## Cautions
- No direct device manipulation commands available in current action space
- Must rely on policy interpretation and retrieved skill logic for configuration
- Historical records show need for careful state verification to avoid incorrect toggles
- Limited ability to confirm device states without explicit observation feedback

Current observations and environment feedback always override this skill.