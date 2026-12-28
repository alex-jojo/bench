# Devices That Should Be On

- **a** — Always ON.

- **b** — ON if remote_attendees is true or breakout_groups is true or presentation is true. OFF if remote_attendees is false and breakout_groups is false and presentation is false.

- **c** — When presentation is true, Include 'c' (projector). When presentation is false, Skip 'c' (projector).

- **d** — ON if remote_attendees is true or breakout_groups is true. OFF if remote_attendees is false and breakout_groups is false.

- **e** — When presentation is true, Include e (Lectern amplification). When presentation is false, Skip e (Lectern amplification). Unresolved — Conflicting evidence in case R07 where 'presentation' is true but 'e' is not included, despite the skill stating it should be required.

- **f** — ON if breakout_groups is true or presentation is true or remote_attendees is true. OFF if breakout_groups is false and presentation is false and remote_attendees is false. Unresolved — Case R10 shows a conflict where breakout_groups is true but 'f' was included with a reward of 0, suggesting it may not be required despite the skill's claim.

- **x** — ON if training is false and presentation is false and breakout_groups is false and remote_attendees is false. OFF if training is true or presentation is true or breakout_groups is true or remote_attendees is true.

- **y** — Always OFF.
