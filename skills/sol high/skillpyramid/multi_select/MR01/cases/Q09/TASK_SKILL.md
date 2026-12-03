# Infer and Verify the Room Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which catalog devices must be on for the current booking and confirm readiness only when the complete room state matches that target.

## Possible Strategies
- **Use a verified exact match.** Match the venue and all five booking attributes: presentation, remote attendees, training, large meeting, and breakout groups. A successful episode’s final on-list is the exact target for that profile, regardless of its starting settings. Compare successful final lists if several records match; investigate any conflict before relying on them.
- **Infer each device separately if no successful episode matches.** Consider both constant rules and all Boolean rules using one or two attributes. Discard rules that conflict with confirmed historical settings, then evaluate the survivors on the current profile. A device’s target is determined if all surviving rules agree, even if the rule itself is not unique. If survivors disagree, leave the target unresolved. If none survive, recheck the evidence and profile rather than guessing.

## Retrieved Lessons
- R08, R09, R17, R01, and R05 show why the final on-list matters more than the sequence of changes: it confirms untouched devices as well as changed ones. A nearby profile is useful for testing candidate rules, not for copying its full target.
- R07 shows how to extract partial evidence from a failed episode. A reward of 1 confirms the setting applied, whether on or off. A zero by itself is inconclusive. If the record shows that the first successful change moved a device away from its known starting state and earned zero, the starting state was correct. R07 confirms that `y` belonged off this way, but its failed submission does not establish whether untouched `e` belonged on.
- For the supplied MR01 booking—large training, no presentation, no remote attendees, and no breakouts—none of the retrieved profiles is an exact match. Combining their evidence under the two-attribute limit establishes that `c` and `f` belong off. The supplied records do not settle `a`, `b`, `d`, `e`, `x`, or `y`. For example, both “always off” and “on only for training without remote attendees” fit the recorded settings for `y` but disagree on this booking.

## Execution Checklist
1. Read the current booking, catalog, complete on-list, episode status, and remaining call count. Keep starting settings separate from evidence about the target.
2. Record an on, off, or unresolved target for every catalog device. The target is complete only when no device remains unresolved. Seek more reference evidence if needed; do not submit an assumed target.
3. Compare the complete target and live on-list as sets. Required devices missing from the on-list need to be on; devices on but absent from the target need to be off. Leave matching devices alone.
4. Plan one change at a time and verify the complete updated on-list after each change. A rejection changes no switch but still consumes a call. Only an open episode permits further action, and one of the 12 calls must remain available for confirmation.
5. Confirm readiness as soon as the complete live on-list equals the verified target, including immediately if it already matches. Do not claim readiness before the environment acknowledges it.

## Cautions
The supplied action space is empty, so this skill specifies decision and verification criteria, not executable commands. Do not probe live switches to infer the policy: live rewards are hidden. Do not infer a complete target from a failed outcome, an uncredited switch, the starting settings, or keyword similarity to a retrieved profile.

Current observations and environment feedback always override this skill.