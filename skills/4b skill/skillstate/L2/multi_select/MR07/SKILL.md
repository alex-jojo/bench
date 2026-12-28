# Devices That Should Be On

- **a** — Always ON.

- **b** — Always ON.

- **c** — ON if presentation is true. OFF if presentation is false.

- **d** — ON if remote_attendees is true or (large_meeting is true and training is true). OFF if remote_attendees is false and large_meeting is true and training is false.

- **e** — When presentation is true, Include 'e' (Lectern amplification) as it is required for presentations. When presentation is false, Skip 'e' (Lectern amplification) as it is unnecessary without a presentation.

- **f** — ON if training is true or breakout_groups is true or remote_attendees is true. OFF if training is true and remote_attendees is true and breakout_groups is false. OFF if training is false and breakout_groups is false and remote_attendees is false. Unresolved — Conflicting evidence in case R02 (presentation true, remote_attendees true, 'f' not enabled) and case R12 (training true, 'f' enabled) suggests ambiguity in the rule's application.

- **x** — OFF if breakout_groups is true. Unresolved — The skill's claim that 'x' is required for breakout_groups conflicts with training cases where 'x' was enabled but not required (reward 0). Training evidence takes precedence, so 'x' is not required for breakout_groups.

- **y** — ON if training is true or presentation is true. OFF if training is false and presentation is false.
