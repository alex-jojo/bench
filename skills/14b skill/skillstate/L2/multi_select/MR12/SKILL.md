# Devices That Should Be On

- **a** — Always ON.

- **b** — ON if training && breakout_groups. OFF if !training || !breakout_groups. Unresolved — The rule may not account for cases where 'b' is required even when training or breakout_groups are false, as seen in some successful outcomes.

- **c** — ON if presentation. OFF if not presentation.

- **d** — ON if remote_attendees. OFF if not remote_attendees.

- **e** — ON if training. OFF if not training.

- **f** — When breakout_groups is true, Include 'f' (Shared whiteboard link) when breakout_groups is true. Observed reward 1 in MR12-012 and task success in case outcomes where breakout_groups is true. When breakout_groups is false, Skip 'f' (Shared whiteboard link) when breakout_groups is false. Observed reward 0 in MR12-004 and task failure in case outcomes where breakout_groups is false.

- **x** — Always OFF.

- **y** — Always OFF.
