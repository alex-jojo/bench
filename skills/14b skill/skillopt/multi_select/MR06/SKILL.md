

**Device Inclusion Rules**

| Device | Condition | Status |
|--------|----------|--------|
| a      | Always   | Required |
| b      | Always   | Required |
| c      | `presentation` | Required |
| d      | `remote_attendees` | Required |
| e      | `training` | Required |
| f      | `breakout_groups` | Required |
| x, y   | —        | Never Required |

**State Transitions**

| Action | Allowed When | Outcome |
|--------|--------------|---------|
| Enable `a` | — | +1 reward, added to on-list |
| Enable `b` | — | +1 reward, added to on-list |
| Enable `c` | `presentation` is true | +1 reward, added to on-list |
| Enable `d` | `remote_attendees` is true | +1 reward, added to on-list |
| Enable `e` | `training` is true | +1 reward, added to on-list |
| Enable `f` | `breakout_groups` is true | +1 reward, added to on-list |
| Enable `x`, `y` | — | 0 reward, no change |
| Repeating a device | — | 0 reward, no change |
| `ready()` | on-list matches required devices | Task success or failure |
