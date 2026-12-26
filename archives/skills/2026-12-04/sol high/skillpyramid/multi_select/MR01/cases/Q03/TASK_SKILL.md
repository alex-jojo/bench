# Infer and Verify the Room Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which catalog devices should be on or off for the current booking, reconcile the room with that target, and confirm readiness only after verifying the entire room.

## Possible Strategies
- **Exact profile match:** Match the venue and all five booking attributes. A successful record for that profile supplies the complete target: listed catalog devices are on and every omitted catalog device is off. The starting on-list does not need to match.
- **Policy inference:** If there is no exact successful match, evaluate each device independently. Consider always on, always off, and every Boolean truth table on each single attribute or pair of attributes. Do not restrict the search to positive conditions or common patterns such as AND and OR. Discard rules that disagree with confirmed historical settings. A device is resolved for the current profile when every surviving rule predicts the same setting, even if those rules disagree on other profiles. Mixed predictions mean unresolved; no surviving rule signals a conflict to investigate.

## Retrieved Lessons
- R01, R08, R09, R17, and R05 show why a successful final on-list is stronger evidence than a list of rewarded changes: success also confirms untouched devices and devices left off. Do not replay the historical switch sequence or transfer a final list to a partially matching profile.
- R07 shows how to recover individual settings from a failed attempt. A reward of 1 confirms the direction set, including an off setting. R07 also confirms that `y` belonged off: it started off, and its first successful change away from that starting state earned 0. If on had been the target, that change would have earned 1. An untouched device such as `e` remains unresolved by that failed record alone.
- A close profile is not an exact match. R01 matches the supplied booking except for presentation. Across the supplied records, both “`c` is on for presentations” and “`c` is on only for large presentations” fit the confirmed settings for `c`, but they disagree for the current small presentation. The supplied evidence therefore does not establish a complete target for this booking.

## Execution Checklist
1. Record the venue, catalog, complete current on-list, episode status, and remaining call count. Separately record whether a presentation is planned, anyone is remote, the session is training, the organizer describes the group as large, and attendees will split into groups. Do not infer booking facts from switch positions.
2. Group historical attempts by venue and complete booking profile. Compare their final on-lists even when their starting states differ. Record exact settings from successful final lists and individual settings from credited corrections. Flag conflicting confirmed settings before using them.
3. For any profile without an exact successful match, test the permitted rules against the confirmed evidence and evaluate the survivors on the current profile. Keep a separate on, off, or unresolved finding for every catalog device. Seek additional reference evidence for unresolved settings rather than guessing.
4. Once the complete target is supported, compare it with the latest on-list in both directions: required devices missing from the list and nonrequired devices present on it. Budget one action per mismatch plus one for readiness confirmation. No executable action space was supplied here; use only actions authorized by the live environment.
5. While the episode is open, correct one mismatch at a time and reread the complete on-list, status, and remaining budget after each result. A rejected action leaves the room unchanged but consumes a call. If the starting list already equals the target, confirm readiness without changing switches. Otherwise, confirm only after the verified on-list exactly equals the target and the episode is still open.

## Cautions
A failed outcome alone does not identify a wrong switch. A zero reward on its own is not a target label: check the historical starting state, whether the setting was the first successful change away from that state, and whether it could already have been credited. Live rewards are hidden, so do not spend the 12-call budget probing guesses. Treat readiness acceptance as confirmation of submission, not as access to the hidden grade.

Current observations and environment feedback always override this skill.