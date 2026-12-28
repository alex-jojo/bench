# Devices That Should Be On

- **a** — Always ON.

- **b** — Always ON.

- **c** — ON if training is true or large_meeting is true. OFF if training is false and large_meeting is false. Unresolved — Conflicting evidence in case R03 suggests that 'c' is required when training is true but the reward was 0, which contradicts the expected 1 for required devices.

- **d** — ON if training is true or breakout_groups is true or remote_attendees is true. OFF if training is false and breakout_groups is false and remote_attendees is false.

- **e** — When presentation is true, Include device 'e' (Lectern amplification). Observed effect: Enabled when 'presentation' is true, first valid call earns 1 (required). When presentation is false, Skip device 'e'. Observed effect: No reward (unnecessary) when 'presentation' is false.

- **f** — ON if breakout_groups is true. OFF if breakout_groups is false.

- **x** — When training is true and presentation is true, Include x (Background music). When training is false or presentation is false, Skip x (Background music).

- **y** — ON if remote_attendees is true or training is true or breakout_groups is true. OFF if remote_attendees is false and training is false and breakout_groups is false.
