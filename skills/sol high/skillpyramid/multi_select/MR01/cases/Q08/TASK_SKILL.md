# Infer the MR01 Room Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which catalog devices must be on and which must be off for the current booking. Verify the complete room state before confirming readiness.

## Possible Strategies
Prefer a successful historical episode from the same venue that matches all five booking attributes. Its final on-list is the exact target, regardless of its starting state or which devices were touched. If multiple successful episodes match, compare their final on-lists as sets. Resolve any disagreement before treating the target as verified.

If there is no exact match, build evidence separately for each catalog device. Consider both constant settings and every Boolean rule using one or two booking attributes. For each attribute pair, consider all possible truth tables; the policy does not restrict rules to positive AND or OR. Discard rules that contradict verified historical settings. Evaluate the remaining rules on the current booking: if they all predict the same setting, that setting is established even if the rule itself is not unique. If they disagree, the setting remains unresolved. If none survive, recheck the evidence, venue, catalog, and attribute order.

## Retrieved Lessons
- `multi-select-mr01-r08`, `multi-select-mr01-r09`, `multi-select-mr01-r17`, `multi-select-mr01-r05`, and `multi-select-mr01-r13` supply complete successful targets for their own profiles. Those targets include devices that started correct and were never touched. Similar starting settings or a shared “large” label do not justify transferring a target.
- `multi-select-mr01-r07` supplies partial evidence for a large meeting **with** breakouts: `a` and `b` are on and `d`, `f`, and `y` are off. The failed submission leaves `e` and other unconfirmed settings unresolved. A historical reward of 1 confirms the credited setting in either direction. A zero is informative only in a trace that proves a valid first change away from the initial setting with no prior credit: if the new setting were the target, that change would have earned 1. This is why R07 establishes `y` as off.
- For the supplied large-only MR01 booking, none of the retrieved profiles matches all five attributes. Using the supplied records as evidence for the same catalog, the surviving rules agree that `a` and `b` are on and `d`, `f`, and `y` are off. They do not resolve `c`, `e`, or `x`. For example, `c` could follow “presentation” or “presentation or no remote attendees”; both fit the evidence but disagree for this booking. The starting on-list does not break that tie.

## Execution Checklist
1. Read the venue, catalog, five booking attributes, and complete live on-list separately. The attributes are presentation planned, anyone remote, training session, organizer-described large group, and breakout groups planned. Do not substitute keyword overlap or starting device states for these facts.
2. Establish a target for every catalog ID using an exact historical match or independent rule inference. In a successful episode, absence from the complete final on-list means off for a device in that episode’s catalog. Keep unresolved devices separate from confirmed off devices.
3. Compare the target and live on-lists in both directions: identify required devices that are missing and nonrequired devices that are still on. If the complete target is established and already matches, no switch changes are needed before confirming readiness.
4. If actions are available, check that the episode is open and that the remaining budget covers the mismatches plus one readiness call. Correct one mismatch at a time and recheck the complete returned on-list, status, and call count after each change. A rejection leaves the switch state unchanged but consumes a call.
5. Confirm readiness only after the latest complete on-list exactly matches the established target. If any catalog setting remains unresolved, seek more evidence rather than treating the room as ready. The supplied action space is empty, so this checklist specifies state checks and decisions, not executable operations.

## Cautions
A failed historical episode does not identify a particular wrong switch, and a zero reward alone does not establish either setting. Live rewards are hidden, so probing switches cannot resolve policy uncertainty. Do not replay historical changes, infer the catalog size from a final on-list, or spend the call reserved for readiness.

Current observations and environment feedback always override this skill.