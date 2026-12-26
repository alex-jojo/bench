# Devices That Should Be On

- **a** — ON if any of presentation, remote_attendees, training, large_meeting, or breakout_groups is true.

- **b** — ON if remote_attendees OR training OR breakout_groups OR large_meeting. Always OFF.

- **c** — ON if presentation. OFF if not presentation.

- **d** — When remote_attendees, Include d (Video conferencing terminal) for remote attendees. When not remote_attendees, Skip d (Video conferencing terminal) when no remote attendees.

- **e** — When large_meeting, Include device e (Lectern amplification) because it is required in large meetings. Skip device e (Lectern amplification) because it is not required in small meetings.

- **f** — When breakout_groups and remote_attendees, Include device f. Skip device f.

- **x** — Always OFF.

- **y** — Always OFF.
