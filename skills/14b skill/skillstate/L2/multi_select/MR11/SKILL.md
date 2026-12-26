# Devices That Should Be On

- **a** — Always ON.

- **b** — ON if remote_attendees or large_meeting. OFF if not (remote_attendees or large_meeting).

- **c** — When presentation=true, Include 'c' (projector) when a presentation is planned. Observed reward 1 in buckets MR11-009 for cases with presentation=true. When presentation=false, Skip 'c' (projector) when no presentation is planned. Observed reward 0 in buckets MR11-001 for cases with presentation=false.

- **d** — ON if remote_attendees. OFF if not remote_attendees. Unresolved — Conflicting evidence in R07 where remote_attendees is true but d was not enabled and task succeeded, suggesting d may not always be required when remote_attendees is true.

- **e** — ON if large_meeting. Always OFF.

- **f** — ON if breakout_groups is true. OFF if breakout_groups is false.

- **x** — Always OFF.

- **y** — Always OFF.
