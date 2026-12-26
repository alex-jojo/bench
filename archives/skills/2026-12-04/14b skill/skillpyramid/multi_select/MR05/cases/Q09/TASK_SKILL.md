# Meeting Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Room setup policy for large meetings with training sessions, ensuring device states align with booking attributes.

## Possible Strategies
1. Evaluate the booking attributes (large_meeting: true, training: true) to determine required device states.
2. Apply attribute-specific device rules from historical data.
3. Adjust device states incrementally, verifying changes after each step.
4. Confirm readiness when all required devices are on and others are off.

## Retrieved Lessons
- **room-configuration-policy**: Attribute-based device state determination framework.
- **multi-select-mr05-r08**: Training/meeting device correlation patterns (e.g., a/b on with training, f off with remote_attendees).
- **multi-select-mr05-r19**: Presentation/training setup interactions (e.g., a/c/e/x on with presentation/training).

## Execution Checklist
1. **Analyze booking attributes**: Confirm large_meeting (true) and training (true) are active.
2. **Check initial device state**: Current on-list includes c, e, f, y.
3. **Apply attribute-specific rules**:
   - **large_meeting: true** → Device c must be on (already satisfied).
   - **training: true** → Consider rules from multi-select-mr05-r08 (a/b on if remote_attendees is true, but it's false here).
   - No explicit rule for training alone, but multi-select-mr05-r19 suggests a/c/e/x on with presentation/training (presentation is false, so partial relevance).
4. **Adjust non-required devices**:
   - If no rule requires e, f, or y, they should be turned off.
   - Device y was turned off in R14 when presentation and remote_attendees were true (not directly applicable here, but may indicate a pattern).
5. **Verify changes**:
   - Use set_device to adjust e, f, y to off if not required.
   - Confirm all required devices (c) are on and others are off.
6. **Call ready()** when the target state is achieved.

## Cautions
- Rules are provisional and may require refinement based on additional data.
- Conflicting attribute combinations (e.g., training without remote_attendees) may not have explicit rules.
- A single episode cannot confirm universal rules; policies must be validated across multiple bookings.

Current observations and environment feedback always override this skill.