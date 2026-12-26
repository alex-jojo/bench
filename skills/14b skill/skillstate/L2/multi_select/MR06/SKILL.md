# Devices That Should Be On

- **a** — Always ON.

- **b** — ON if remote_attendees or breakout_groups or training. OFF if not (remote_attendees or breakout_groups or training).

- **c** — When presentation is true, Include device 'c' (Projector) when a presentation is planned, as observed in successful cases like R01 and R08 where enabling 'c' earned a reward of 1. However, conflicting cases like R05 (presentation true but 'c' not required) suggest uncertainty. This condition is supported by MR06-009 (reward 1 in presentation scenarios) but contradicted by MR06-001 (reward 0 in some presentation cases). When presentation is false, Skip device 'c' (Projector) when no presentation is planned, as seen in cases like R04 and R06 where enabling 'c' earned 0 reward. This aligns with MR06-001 (reward 0 in non-presentation scenarios). Unresolved — Conflicting evidence exists: presentation=true cases (e.g., R05) show 'c' may not be required, while others (R01, R08) require it. The rule based on 'presentation' is partially supported but lacks full consistency across all cases.

- **d** — When remote_attendees is true, Include d (Video conferencing terminal) with observed reward 1. When remote_attendees is false, Skip d (Video conferencing terminal) with observed reward 0.

- **e** — When training=true, Include 'e' (Lectern amplification). When training=false, Skip 'e' (Lectern amplification).

- **f** — When breakout_groups is true, Include device f (Shared whiteboard link) when breakout_groups is true. This is supported by 10 consistent cases where enabling f earned a reward of 1 when breakout_groups was true, and one counterexample where breakout_groups was false and enabling f earned 0, confirming the condition is strictly tied to breakout_groups. When breakout_groups is false, Skip device f (Shared whiteboard link) when breakout_groups is false. This is supported by cases where enabling f earned 0 reward when breakout_groups was false, and successful final sets that excluded f in such scenarios.

- **x** — Skip device x (Background music). The device was not required in any scenarios. Enabling it did not contribute to task success and was associated with failed outcomes in cases where it was included.

- **y** — Skip y (Decorative lights).
