# Devices That Should Be On

- **a** — ON if large_meeting is true or remote_attendees is true or presentation is true or training is true.

- **b** — ON if training is true or remote_attendees is true or presentation is true. Always OFF. Unresolved — Conflict in case R02: Training and remote_attendees are true, but reward is 0, suggesting 'b' was unnecessary despite skill's claim.

- **c** — ON if presentation is true. OFF if presentation is false.

- **d** — ON if remote_attendees is true. ON if training is true and presentation is true and breakout_groups is true.

- **e** — ON if large_meeting is true and (presentation is true or breakout_groups is true). Always OFF.

- **f** — ON if breakout_groups is true. OFF if breakout_groups is false.

- **x** — Always OFF.

- **y** — Always OFF.
