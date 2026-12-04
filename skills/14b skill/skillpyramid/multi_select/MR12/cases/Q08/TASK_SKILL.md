# Conditional Room Configuration for Large Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional device setup for large meetings based on venue policy and booking attributes

## Possible Strategies
1. Evaluate the booking attributes to identify active conditions (only large_meeting is true in this case)
2. Apply attribute-specific rules from retrieved skills to determine required device states
3. Adjust devices to match target configuration while respecting constraints
4. Confirm completion with ready() when all required devices are on and others are off

## Retrieved Lessons
- **conditional-device-configuration**: Provides framework for attribute-based device configuration
- **multi-select-mr12-r20**: Indicates relevance to current devices and large meeting setup
- **multi-select-mr12-r17**: Suggests that large_meeting may require devices a, b, d when combined with other attributes
- **multi-select-mr12-r04**: Shows that breakout_groups and training can influence device states, but these are false here

## Execution Checklist
1. **Analyze booking attributes**:
   - large_meeting = true
   - presentation = false
   - remote_attendees = false
   - training = false
   - breakout_groups = false

2. **Apply attribute-specific rules**:
   - No explicit rules for large_meeting alone in retrieved skills
   - Consider inferred patterns from similar cases (e.g., multi-select-mr12-r17 suggests a, b, d may be required when large_meeting is true with other attributes)
   - Assume devices not explicitly required by active attributes should be turned off

3. **Adjust devices**:
   - Initial on-list: c, e, f, y
   - Based on multi-select-mr12-r20, devices c, e, f, y were on in a different context but may need adjustment
   - If large_meeting requires additional devices (e.g., a, b, d), turn them on
   - If devices like e and y are not required for large_meeting, turn them off

4. **Verify completion**:
   - All required devices are on
   - All non-required devices are off
   - Call ready() only when target state is fully achieved

## Cautions
- Requires explicit device-policy mapping not provided in context
- Assumes initial state may already match target configuration
- Limited rules for large_meeting alone; decisions may involve educated guesses
- Conflicts between attributes are resolved by prioritizing attribute-specific rules (though none are active here)
- If task fails, review device configuration against all retrieved skills for potential missing rules

Current observations and environment feedback always override this skill.