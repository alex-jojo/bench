

## Device Requirements Rules

| Device                | ID | Condition                                                                 | Evidence Support |
|-----------------------|----|-------------------------------------------------------------------------|------------------|
| Main lighting         | a  | Always required                                                         | R03, R04, R13    |
| Door occupancy sign   | b  | Always required                                                         | R03, R18, R19    |
| Projector             | c  | Required if `presentation` is true **or** `training` is true          | R03, R13, R08    |
| Video conferencing terminal | d  | Required if `large_meeting` is true **or** `remote_attendees` is true **or** `breakout_groups` is true | R03, R13, R01, R07, R15 |
| Lectern amplification | e  | Required if `training` is true **and** `breakout_groups` is false     | R03, R13, R18    |
| Shared whiteboard link | f  | Required if `breakout_groups` is true **and** `remote_attendees` is true | R02, R10         |

### Constraints
- Only enable devices explicitly listed above.
- Avoid enabling decorative lights (y) or background music (x) as they are never required (R14).
