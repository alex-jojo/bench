# Configure Room for Remote Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes and initial observation to ensure all required devices are on and others are off for a remote meeting.

## Possible Strategies
1. Check booking attributes (remote_attendees, presentation, training, etc.) 
2. Apply device configuration rules based on the policy 
3. Adjust switches incrementally using set_device 
4. Call ready() when all required devices are properly configured

## Retrieved Lessons
- Use the booking attributes to determine device states: 
  - remote_attendees=true requires turning on devices a, d, f 
  - remote_attendees=true requires turning off devices f, x 
  - Other attributes (presentation, training, etc.) are false in this case 

## Execution Checklist
- Verify remote_attendees is true in booking attributes
- Check current device state (devices a and x are already on)
- Turn on device d if it's off
- Turn on device f if it's off
- Turn off device f if it's on
- Turn off device x if it's on
- Confirm all required devices are on and others are off
- Call ready() when configuration is complete

## Cautions
- Conflicting rules for device f (turn on/off) must be resolved by applying both actions
- Initial device state (a and x on) may require overriding default behavior
- Ensure only one call to ready() is made at the end
- Watch for attribute conflicts that may require manual adjustment

Current observations and environment feedback always override this skill.