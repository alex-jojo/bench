# Devices That Should Be On

- **a** — Always ON. OFF if never.

- **b** — ON if training OR large_meeting OR breakout_groups OR remote_attendees. OFF if NOT (training OR large_meeting OR breakout_groups OR remote_attendees).

- **c** — ON if presentation and remote_attendees. Always OFF.

- **d** — When training: true, Include d (Video conferencing terminal) with observed reward 1. When training: false, Skip d (Video conferencing terminal) with observed reward 0.

- **e** — ON if large_meeting. Always OFF.

- **f** — ON if breakout_groups. OFF if not breakout_groups.

- **x** — Always OFF.

- **y** — Always OFF.
