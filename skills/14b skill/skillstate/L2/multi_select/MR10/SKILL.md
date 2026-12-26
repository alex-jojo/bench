# Devices That Should Be On

- **a** — Always ON. OFF if never.

- **b** — Always ON.

- **c** — ON if presentation=true and breakout_groups=false. OFF if presentation=false or breakout_groups=true.

- **d** — ON if remote_attendees is true. OFF if remote_attendees is false.

- **e** — ON if training. OFF if not training.

- **f** — When breakout_groups and remote_attendees, Include f (Shared whiteboard link) for task success in cases with both breakout groups and remote attendees. When not (breakout_groups and remote_attendees), Skip f (Shared whiteboard link) as it's unnecessary when either breakout groups or remote attendees is false.

- **x** — Skip device x (Background music). Observed outcome: reward 0 in all cases, indicating it is not part of the required device set for any combination of attributes (small/large group, remote attendance, training, presentation, breakout groups) present in the cases. When never, Include device x (Background music). No observed cases where this action resulted in a reward of 1, indicating it is never required.

- **y** — Skip device y (Decorative lights) as it is never required in any observed scenarios, evidenced by zero reward in all cases where it was enabled (R14, R16, R18). Successful final sets do not include 'y' as a required device.
