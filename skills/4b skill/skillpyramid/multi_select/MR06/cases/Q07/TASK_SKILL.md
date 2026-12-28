# Setup Training Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Setup for Training Sessions. Identify and enable required devices based on the booking attributes.

## Possible Strategies
1. **Evaluate each device against the training attribute and other relevant factors**.
2. **Enable devices required by the fixed setup policy**.
3. **Confirm room readiness after enabling all required devices**.

## Retrieved Lessons
- **Main lighting (a)** is always required for any training session (fixed setup policy).
- **Remote attendees (false)** and **breakout groups (false)** mean video conferencing (d) and shared whiteboard (f) are not required.
- **Presentation (false)** means projector (c) and lectern amplification (e) are not needed.
- **Door occupancy sign (b)** is part of the fixed setup but not explicitly tied to the current attributes.

## Execution Checklist
1. **Check attributes**: Training is true, others are false.
2. **Enable main lighting (a)** as it is always required.
3. **Call ready()** after enabling all required devices.

## Cautions
- Do not assume device requirements based on names; follow the fixed policy and attribute logic.
- If the final on-list does not match the required devices, re-evaluate based on attributes and policy.
- The fixed setup policy may include additional devices, but they are not explicitly tied to the current attributes.