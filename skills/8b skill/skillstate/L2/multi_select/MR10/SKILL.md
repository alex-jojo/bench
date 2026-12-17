# Devices That Should Be On

- **a** — Always ON.

- **b** — ON if remote_attendees = true or large_meeting = true. OFF if remote_attendees = false and large_meeting = false.

- **c** — ON if presentation is true. OFF if presentation is false. Unresolved — The counterexample in MR10-001 (presentation true, breakout_groups true) shows conflicting reward 0, but this is a single case with limited data. The primary pattern remains that 'c' is rewarded when presentation is true, suggesting it is required for presentations regardless of other attributes.

- **d** — ON if remote_attendees is true. ON if training is true and breakout_groups is true.

- **e** — ON if training is true and presentation is true. OFF if training is true and presentation is false.

- **f** — ON if breakout_groups and (presentation or remote_attendees). OFF if not (breakout_groups and (presentation or remote_attendees)).

- **x** — Always OFF.

- **y** — OFF if presentation is true and breakout_groups is false.
