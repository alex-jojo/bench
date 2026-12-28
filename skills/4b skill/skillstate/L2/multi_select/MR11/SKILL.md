# Devices That Should Be On

- **a** — Include enable_device(a).

- **b** — ON if training is true or large_meeting is true or remote_attendees is true or breakout_groups is true or presentation is true. OFF if training is false and large_meeting is false and remote_attendees is false and breakout_groups is false and presentation is false.

- **c** — When presentation is true, Include projector (c). When presentation is false, Skip projector (c).

- **d** — ON if remote_attendees is true or (training is true and presentation is true). OFF if remote_attendees is false and (training is false or presentation is false).

- **e** — When training is true and presentation is true and large_meeting is true, Include 'e' (Lectern amplification) when the meeting is a training session, a presentation is planned, and the group is described as large. When training is true and (presentation is false or large_meeting is false), Skip 'e' (Lectern amplification) when the meeting is a training session but no presentation is planned or the group is not described as large.

- **f** — ON if training is true or breakout_groups is true. OFF if training is false and breakout_groups is false.

- **x** — ON if presentation is true. OFF if presentation is false.

- **y** — Always OFF.
