# Devices That Should Be On

- **a** — Always ON.

- **b** — Always ON.

- **c** — ON if presentation is true. OFF if presentation is false.

- **d** — ON if remote_attendees. OFF if not remote_attendees.

- **e** — ON if training is true. OFF if training is false.

- **f** — ON if training is true and breakout_groups is true. Always OFF. Unresolved — The reward for 'f' is inconsistent in cases with training and breakout groups (e.g., R17: reward 1, R20: reward 0). This suggests additional dependencies not captured by the two attributes. However, the fixed policy restricts rules to at most two attributes, so the most consistent rule is based on training and breakout_groups.

- **x** — Always OFF.

- **y** — Always OFF.
