# Devices That Should Be On

- **a** — ON if training is false. OFF if training is true.

- **b** — Always ON.

- **c** — ON if presentation is true and (training is true or large_meeting is true) or (breakout_groups is true and presentation is true). OFF if presentation is false.

- **d** — When remote_attendees is true, Include enable_device(d). When remote_attendees is false, Skip enable_device(d).

- **e** — ON if training is true and presentation is true. OFF if training is false or presentation is false.

- **f** — ON if presentation is true and breakout_groups is true. OFF if presentation is false or breakout_groups is false.

- **x** — ON if breakout_groups is true. OFF if breakout_groups is false.

- **y** — OFF if training is true and presentation is true and breakout_groups is true and large_meeting is false and remote_attendees is false. OFF if training is true and presentation is true and breakout_groups is true and large_meeting is true and remote_attendees is true.
