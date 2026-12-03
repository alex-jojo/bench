# Set the meeting room switches

Use the booking to compute the **final** on-list. A successful `ready()` identifies every switch's target, including switches that nobody touched.

| Device | Target on when | Evidence |
|---|---|---|
| `a` | Always | R01 step 1 and R16 step 1 earn 1 for turning it on. It starts on and remains on in the successful R05 step 5. |
| `b` | Always | R04 step 2 and R16 step 2 earn 1 for turning it on. R01 step 4 succeeds with it still on from the start. |
| `c` | `presentation` | R09 step 2 earns 1 for turning it on. Without a presentation, R05 step 1 earns 1 for turning it off. |
| `d` | `remote_attendees` | R05 step 2 and R17 step 3 turn it on for remote attendance. R01 step 2 and R13 step 3 turn it off for in-person bookings, all earning 1. |
| `e` | `training` **or** `large_meeting`, including both | Small training R12 step 2 and large regular R09 step 4 earn 1 for turning it on. R08 step 4 succeeds with it on for both flags. R01 step 4 succeeds with it off for neither. |
| `f` | `remote_attendees` **and** `breakout_groups` | R05 step 4 turns it on with both. R04 step 3 turns it off for in-person breakouts, and R16 step 4 turns it off for remote attendance without breakouts. All three earn 1. |
| `x` | Never | R01 step 3, R09 step 5 and R16 step 5 earn 1 for turning it off. |
| `y` | Never | R04 step 4, R12 step 4 and R20 step 5 earn 1 for turning it off. |

Compare the target with the current `on` list. Call `set_device(device, on)` for each difference, using the exact ID and a JSON boolean. Set missing targets to `true` and surplus switches to `false`, in any order. Recheck the returned full list after each call. As soon as it matches, call `ready()` with empty arguments, immediately if the starting state was already correct. Reserve one of the 12 calls for it.

The table fits all 20 records uniquely within the two-attribute policy class. A failed room can contain correct changes. In R03, steps 1–3 and 5 earned 1, but step 4 turned the initially correct `e` off and step 6 failed. A zero alone does not identify the target, and live rewards are hidden.
