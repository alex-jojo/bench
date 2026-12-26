# Devices That Should Be On

- **a** — ON if presentation or training or breakout_groups. OFF if not (presentation or training or breakout_groups).

- **b** — ON if large_meeting OR presentation OR training OR breakout_groups. Always OFF.

- **c** — When presentation is true, Include device 'c' (Projector) with observed reward 1 for first valid enable. When presentation is false, Skip device 'c' (Projector) with observed reward 0 for first valid enable.

- **d** — When remote_attendees = true, Include d, observed reward 1 (e.g., MR03-010, R03, R04, R06, R13, R15, R16, R20). When training = true AND (presentation = true OR breakout_groups = true), Include d, observed reward 1 (e.g., MR03-010, R03, R04, R06, R13, R15, R16, R20). When remote_attendees = false AND (training = false OR (training = true AND (presentation = false AND breakout_groups = false))), Skip d, observed reward 0 (e.g., MR03-002, R01, R02, R07, R08, R10, R12, R14, R17, R18).

- **e** — ON if presentation or training. OFF if not presentation and not training.

- **f** — When training is true, Include 'f' (Shared whiteboard link) because enabling it in training sessions (e.g., R02, R03, R04, R12, R13) earned a reward of 1, indicating it was required. Non-training cases (e.g., R08, R11) received 0, showing it was unnecessary. When training is false, Skip 'f' (Shared whiteboard link) because enabling it in non-training cases (e.g., R08, R11) earned 0, indicating it was unnecessary.

- **x** — Always OFF. When unresolved, No conflicting conditions found; 'x' is never required based on zero reward in all attempts and absence from successful final sets.

- **y** — Always OFF.
