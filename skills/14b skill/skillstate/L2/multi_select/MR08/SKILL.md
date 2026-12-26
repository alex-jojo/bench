# Devices That Should Be On

- **a** — ON if training or breakout_groups. Always OFF. Unresolved — The inclusion of device 'a' in some cases where breakout_groups is true but training is false, and vice versa, introduces ambiguity. The policy may require further refinement based on additional data points.

- **b** — ON if remote_attendees or presentation. Always OFF.

- **c** — When presentation is true, Include device 'c' (Projector). When presentation is false, Skip device 'c' (Projector).

- **d** — ON if remote_attendees. OFF if not remote_attendees.

- **e** — When training is true, Include e, observed reward 1 for first enable in training sessions. When training is false, Skip e, observed reward 0 for first enable in non-training sessions.

- **f** — ON if breakout_groups is true. OFF if breakout_groups is false.

- **x** — Always OFF.

- **y** — Always OFF.
