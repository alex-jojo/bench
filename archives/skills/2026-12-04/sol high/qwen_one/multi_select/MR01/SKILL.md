# Room setup skill

Translate the booking into the five defined Boolean attributes. Set each catalog switch according to this policy:

- **`a`, `b`: always on. `x`, `y`: always off.** The successful final on-lists in R01, R04, R05, R08, R09, R12, R13, R16, R17, and R20 all agree. Those bookings cover all four value combinations for every pair of attributes, ruling out any conditional exception under the two-attribute limit.
- **`c`: on exactly when `presentation` is true.** R04 ends successfully with `c` off; R19 differs only in `presentation` and earns 1 for turning `c` on, despite failing overall.
- **`d`: on exactly when `remote_attendees` is true.** R13 and R20 differ only in remote attendance; their successful final lists have `d` off and on, respectively. For both `c` and `d`, the successful bookings’ pair coverage rules out any second attribute changing the result.
- **`f`: on exactly when `remote_attendees` and `breakout_groups` are both true.** R05 succeeds with `f` on. R07 differs from R05 only in remote attendance, and R11 only in breakouts; both earn 1 for turning `f` off. R09 confirms off when neither condition holds.
- **`e`: on exactly when `training` or `large_meeting` is true.** R16 and R17 isolate size: `e` is off for the small regular meeting and on for the large one. R01 and R10 submit the same `[a,b]` state, but only R10 is training and only R10 fails. The other switches already match their established rules, so R10 requires `e` on. R04 confirms `e` on when both conditions hold.

No alternative policy consistent with the two-attribute limit predicts a different switch state. A successful final list labels every switch, even unchanged ones. A failed submission does not identify the wrong switch by itself. A reward of 1 labels a correction; a zero is diagnostic only if the call actually makes the first change away from the starting state (for example, R15 earns 0 for turning `f` off, so its initially on state was correct).

**Execute:** Compare the target with the complete current on-list. Change only mismatches, one at a time, and verify the updated list after each call. An `ok:false` call changes nothing but consumes a call. Reserve one of the 12 calls for `ready({})`. Call it as soon as the lists match, including immediately if no changes are needed.