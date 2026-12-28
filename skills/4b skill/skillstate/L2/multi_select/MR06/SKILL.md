# Devices That Should Be On

- **a** — Always ON.

- **b** — Always ON.

- **c** — When presentation is true, Include 'c' (Projector). When presentation is false, Skip 'c' (Projector).

- **d** — ON if remote_attendees is true and presentation is true. OFF if remote_attendees is true and presentation is false. OFF if remote_attendees is false and presentation is true. OFF if remote_attendees is false and presentation is false.

- **e** — ON if training is true and (presentation is true or breakout_groups is true). OFF if training is true and presentation is false and breakout_groups is false. Unresolved — Conflicting evidence in MR06-011 and MR06-003 for cases where training is true, presentation is false, and breakout_groups is true.

- **f** — ON if breakout_groups is true. ON if presentation is true and training is false. ON if presentation is true and training is true. Unresolved — Conflicting evidence in case R03 and R05 where 'f' is in the final on-list but first enable gives 0, suggesting 'f' may be required under presentation true but not always.

- **x** — ON if training is true or remote_attendees is true. OFF if training is false and remote_attendees is false.

- **y** — ON if remote_attendees is true or training is true. OFF if remote_attendees is false and training is false.
