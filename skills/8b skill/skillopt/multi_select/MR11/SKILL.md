

## Device Requirements

| Device         | Required If                                                                 |
|----------------|------------------------------------------------------------------------------|
| **a** (Lighting) | Always required                                                             |
| **b** (Door sign) | Always required                                                            |
| **c** (Projector) | presentation is true                                                       |
| **d** (Video conferencing) | remote_attendees is true                                                   |
| **e** (Lectern) | training is true OR presentation is true                                    |
| **f** (Whiteboard) | breakout_groups is true                                                    |
| **x** (Music) | large_meeting is true AND presentation is false                             |
| **y** (Decorative lights) | **Never required** (confirmed by failures)                                 |

Ordered decisions:
- Always enable 'a' (Main lighting) with priority 1.
- Always enable 'b' (Door occupancy sign) with priority 1.
- If presentation is true, enable 'c' (Projector) with priority 3.
- If training is true or presentation is true, enable 'e' (Lectern amplification) with priority 3.
- If remote_attendees is true, enable 'd' (Video conferencing terminal) with priority 4.
- If breakout_groups is true, enable 'f' (Shared whiteboard link) with priority 2.
