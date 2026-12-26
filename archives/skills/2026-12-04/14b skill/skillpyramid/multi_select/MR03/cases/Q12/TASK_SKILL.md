# Room Configuration for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine device activation/deactivation states for meetings with remote attendees (remote_attendees=true) by evaluating policy rules derived from historical data and booking attributes.

## Possible Strategies
1. **Attribute Evaluation**: Focus on remote_attendees=true and other attributes (all false in this case) to determine required device states.
2. **Policy Application**: Use historical patterns where remote_attendees=true required specific devices (a, b, d) to be on and others (y) to be off.
3. **Iterative Adjustment**: Turn off non-required devices (y) and confirm readiness once all required devices are on and others are off.

## Retrieved Lessons
- **device-configuration-booking-attributes**: Provides the framework for attribute-based device configuration, emphasizing up to two attributes per device decision.
- **multi-select-mr03-r11**: Indicates that when remote_attendees=true (and training=true), devices a, b, c, d are on, and y is off. This implies y should be off when remote_attendees=true.
- **multi-select-mr03-r20**: Shows that when breakout_groups=true, x and y are off. While breakout_groups is false here, the pattern of turning off y when remote_attendees=true aligns with this.

## Execution Checklist
1. **Verify Current State**: Confirm devices a, b, d are on (already on per observation).
2. **Turn Off Non-Required Devices**: 
   - Device **y** should be off when remote_attendees=true (based on r11).
   - Device **x** may remain on unless policy dictates otherwise (no explicit rule found, but assume it's not required).
3. **Call ready()**: After adjustments, confirm all required devices are on and others are off.

## Cautions
- **Implicit Policy**: Device functionality mapping is inferred from historical data; explicit device catalog details are not provided.
- **Ambiguity in x**: No clear rule for x when remote_attendees=true. If policy requires x to be off, it must be turned off, but this is unconfirmed.
- **Single Example Limitation**: Rules are provisional and derived from limited historical data. Further validation may be needed.

Current observations and environment feedback always override this skill.