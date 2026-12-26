# Devices That Should Be On

- **a** — ON if presentation is true or breakout_groups is true or remote_attendees is true or training is true. Always OFF. Unresolved — The rule condition uses four attributes (presentation, breakout_groups, remote_attendees, training), but the policy allows conditional rules on at most two attributes. The training evidence supports the four-attribute rule, but it exceeds the two-attribute constraint. This discrepancy may indicate an error in the data or the need to prioritize accuracy over the constraint.

- **b** — Always ON.

- **c** — When presentation is true, Include device 'c' (projector) because the first valid enable earned a reward of 1 when presentation was explicitly true (e.g., MR05-009, R02, R04, R17). When presentation is false, Skip device 'c' (projector) because enabling it earned 0 when presentation was false (e.g., MR05-001, R10, R14).

- **d** — ON if remote_attendees is true. OFF if remote_attendees is false.

- **e** — When training=true, Include 'e' (Lectern amplification). The reward of 1 in all training scenarios (e.g., R10, R16) confirms its necessity whenever training=true. Non-training cases (in_bucket) consistently earn 0 for enabling 'e', validating its conditional requirement. When training=false, Skip 'e' (Lectern amplification). First-use rewards of 0 in non-training cases (e.g., R01, R04, R05) confirm it is unnecessary when training=false.

- **f** — ON if breakout_groups and remote_attendees. OFF if not breakout_groups or not remote_attendees.

- **x** — Always OFF.

- **y** — Always OFF.
