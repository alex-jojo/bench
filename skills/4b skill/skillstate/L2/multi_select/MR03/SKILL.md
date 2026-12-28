# Devices That Should Be On

- **a** — Always ON.

- **b** — ON if training: true and breakout_groups: true. OFF if training: true and breakout_groups: false.

- **c** — When training is true, Include device 'c' (projector). When training is false, Skip device 'c' (projector).

- **d** — When training is true and (remote_attendees is true or breakout_groups is true), Include enable_device(d) Video conferencing terminal (d) is required for training sessions with remote attendees or breakout groups. When training is false or (remote_attendees is false and breakout_groups is false), Skip enable_device(d) Video conferencing terminal (d) is not required for non-training sessions without remote attendees or breakout groups.

- **e** — When breakout_groups is true, Include e (Lectern amplification). When breakout_groups is false, Skip e (Lectern amplification). Unresolved — Conflicting evidence in MR03-003 and MR03-011 about whether e is required when breakout_groups is true or false.

- **f** — When training is true, Include 'f' (Shared whiteboard link). When training is false, Skip 'f' (Shared whiteboard link).

- **x** — ON if presentation is true and breakout_groups is true. OFF if presentation is false or breakout_groups is false. Unresolved — The evidence shows conflicting cases where 'x' is enabled in some scenarios with presentation and breakout groups but not in others, suggesting uncertainty about its conditional requirements.

- **y** — Always OFF.
