# Infer and Verify the Room Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which catalog switches should be on for the current booking, change only mismatches, and confirm readiness only after verifying the complete room state.

## Possible Strategies
- Match historical episodes on all five booking attributes, not on the starting switch state. A successful exact match supplies the full target: listed devices are required on and all other devices in that episode’s catalog are required off. Successful attempts with identical attributes must agree on their final on-lists, even if they started differently.
- Without an exact match, collect evidence separately for each device. A historical reward of 1 confirms the setting reached by that change, whether on or off, even if the episode later failed. A reward of 0 is informative only when the record verifies it was the first successful change away from that device’s known starting state. In that case, the new setting cannot be the target: it would otherwise have earned 1.
- For each device, consider always off, always on, and all Boolean truth tables on each single attribute and each pair of attributes. Discard rules that contradict any confirmed setting. A device’s current target is determined if all remaining rules agree on the current booking, even if they disagree elsewhere. If rules disagree, the device is unresolved; if no rules survive, recheck the evidence and attribute extraction.

## Retrieved Lessons
The retrieved MR01 records use this attribute order: presentation, remote attendees, training, large meeting, breakout groups. Here, `1` means true and `0` means false.

- R01 (`00001`) succeeded with `[a,b]`; R08 (`01110`) with `[a,b,d,e]`; R09 (`10010`) with `[a,b,c,e]`; R17 (`11010`) with `[a,b,c,d,e]`; and R05 (`01011`) with `[a,b,d,e,f]`. Each final list confirms untouched settings as well as corrected ones. Use these as evidence, not as switch-change scripts.
- R07 (`00011`) failed but confirmed `a` and `b` on and `d`, `f`, and `y` off. The first four settings were confirmed by rewarded changes. For `y`, the first successful change from off to on earned zero. The failure does not resolve `e` or any other unconfirmed setting.
- The supplied booking (`11001`) matches none of these records. For example, if `f` is in the current catalog, R05 and R07 differ only in remote attendance, so any rule for `f` must depend on it. R05 and R08 differ only in training and breakouts, so the second input must be one of those. The current booking matches R05 on remote attendance, training, and breakouts, so every surviving rule puts `f` on. This does not establish the full target: for `d`, both remote attendance alone and remote attendance combined with a large group fit the supplied evidence but disagree for this booking.

## Execution Checklist
1. Read the current booking’s five attributes, catalog, complete on-list, episode status, and remaining calls. Keep the observed on-list separate from the inferred target. Do not use an on-list as a substitute for the catalog.
2. Establish a target for every catalog switch from an exact successful match or agreement among surviving rules. If any setting remains unresolved, use additional supplied evidence before treating the room as ready.
3. Compare the latest on-list with the complete target as sets. Count both missing required devices and extra devices that must be off. Check that the episode is open and that the remaining calls cover the mismatches plus one readiness submission, within the 12-call limit.
4. If the sets already match, submit readiness immediately without changing switches. Otherwise, correct one verified mismatch at a time using only operations exposed by the environment. After each attempt, read the complete updated on-list, status, and remaining calls. A rejected attempt consumes a call but changes no switch.
5. Submit readiness only while the episode is open, a call remains, and the complete on-list equals the target. Verify whether the environment accepted the submission; acceptance does not reveal the hidden task grade.

## Cautions
A failed episode does not identify an individual wrong switch. A zero on a repeated setting, a no-op, a rejected attempt, or readiness submission does not establish a device target. Live rewards are hidden, so do not spend calls probing for them. Do not assume a device’s purpose determines its rule, or generalize an exact target from a nearby booking profile.

Current observations and environment feedback always override this skill.