# Devices That Should Be On

- **a** — ON if training or breakout_groups. Always OFF.

- **b** — ON if remote_attendees or large_meeting. ON if training. Always OFF. Unresolved — The rule for device 'b' (Door occupancy sign) is uncertain due to conflicting cases where it was required without remote_attendees or large_meeting (e.g., training sessions), and cases where it was included but task success was false despite those conditions. The L1 skill suggests it's required for remote_attendees or large_meeting, but exceptions exist. Further analysis of case outcomes and attributes is needed to resolve this fully.

- **c** — ON if presentation=true. OFF if presentation=false.

- **d** — ON if remote_attendees is true. OFF if remote_attendees is false.

- **e** — When training: true and breakout_groups: false, Include device 'e' (Lectern amplification). Skip device 'e' (Lectern amplification). When training: true and breakout_groups: true, Skip device 'e' (Lectern amplification). When presentation: true and training: false, Skip device 'e' (Lectern amplification). When presentation: true and training: true, Include device 'e' (Lectern amplification). Unresolved — Conflicting evidence about device 'e' requirements when training is true and breakout_groups is true or false. Some cases indicate inclusion, others exclusion. Presentation alone does not consistently require 'e'.

- **f** — When breakout_groups and remote_attendees, Include 'f' (Shared whiteboard link) with observed reward 1 in MR09-012 (cases O4, O5, O6, O7) when breakout groups and remote attendees are true. Task success in R14 (O6) confirms necessity, while failures in R04 (O4) and R13 (O7) indicate additional dependencies. Skip 'f' (Shared whiteboard link) with observed reward 0 in MR09-004 (cases O1, O2, O3) when breakout groups or remote attendees are false. Task failures in R03 (O1) and R17 (O3) align with absence of required conditions.

- **x** — Always OFF.

- **y** — Always OFF.
