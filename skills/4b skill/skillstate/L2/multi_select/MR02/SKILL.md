# Devices That Should Be On

- **a** — When training is true, Include 'a' (Main lighting). When training is false, Skip 'a' (Main lighting).

- **b** — Include enable_device(b).

- **c** — ON if presentation is true. OFF if presentation is false.

- **d** — When training is true and remote_attendees is true, Include d (Video conferencing terminal). When training is false or remote_attendees is false, Skip d (Video conferencing terminal).

- **e** — When training = true and presentation = true, Include 'e' (Lectern amplification). When training = true and presentation = false, Skip 'e' (Lectern amplification). When training = false and presentation = true, Skip 'e' (Lectern amplification). When training = false and presentation = false, Skip 'e' (Lectern amplification).

- **f** — ON if breakout_groups and remote_attendees. OFF if not (breakout_groups and remote_attendees).

- **x** — Always OFF.

- **y** — Always OFF.
