# Infer and Verify the MR01 Room Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which catalog devices must be on and which must be off for the current MR01 booking. Confirm readiness only when the full live on-list matches the evidence-supported target.

## Possible Strategies
1. **Match the full profile first.** Compare the venue and all five booking attributes, including false values. A successful episode for an exact match supplies the complete target, regardless of its starting state. Compare successful final on-lists for duplicate profiles; if they disagree, recheck the profile and record interpretation before relying on either.
2. **Otherwise, infer each device independently.** For each catalog ID, consider always on, always off, and all Boolean truth tables over one or two booking attributes. Discard any candidate that contradicts a confirmed historical setting. Evaluate every surviving candidate on the current booking. A device is resolved if the candidates agree, even if its underlying rule is not unique. If they disagree, seek more evidence; if none survive, recheck the evidence and assumptions.

## Retrieved Lessons
Read the following profiles in this order: presentation, remote attendees, training, large meeting, breakout groups. In the tuples, `1` means true and `0` means false.

- **R08** (`0,1,1,1,0`): successful on-list `a, b, d, e`. A shared training flag does not make another booking an exact match.
- **R09** (`1,0,0,1,0`): successful on-list `a, b, c, e`. The untouched `b` is part of the target just as much as the devices that changed.
- **R17** (`1,1,0,1,0`): successful on-list `a, b, c, d, e`. Do not generalize this configuration to other profiles.
- **R01** (`0,0,0,0,1`): successful on-list `a, b`. A small, in-person booking with breakouts is not the same as a small, in-person training without breakouts.
- **R05** (`0,1,0,1,1`): successful on-list `a, b, d, e, f`. Use the final target, not the historical sequence of changes.
- **R07** (`0,0,0,1,1`): partial evidence only. Rewarded changes confirm `a` and `b` on and `d` and `f` off. The first successful change of `y` from its initial off state to on earned zero, proving off under the stated reward rules. The failed submission does not resolve the other devices.

For every successful row, catalog devices omitted from the final on-list are confirmed off. A historical reward of 1 confirms the state set by that change even if the episode later failed.

## Execution Checklist
1. Read the live venue, five booking attributes, device catalog, complete on-list, remaining calls, and status when supplied. The current example is training only (`0,0,1,0,0`), with `c, e, f, y` initially on. The starting on-list is not policy evidence.
2. Record an on, off, or unresolved decision for every catalog ID. None of the supplied successful profiles exactly matches the training-only booking. The records support `c` and `f` off for it, but do not establish the full target: for example, both “always on” and “on except for small trainings” fit the recorded settings for `a` and disagree here.
3. Once the full target is established, compare it with the latest on-list in both directions: identify missing required devices and currently on devices that should be off. If the lists already match, proceed directly to readiness confirmation without switch changes.
4. Where room controls are available and the episode is open, correct only mismatches, one device at a time. After each result, recheck the complete on-list, status, and remaining budget. A rejection leaves the room unchanged but consumes a call. Keep one of the 12 calls in reserve for readiness confirmation.
5. Confirm readiness only while the episode is open and the complete on-list exactly matches the target. A response with ready status confirms submission, not the hidden final grade.

## Cautions
A failed submission alone does not identify a wrong switch. Zero reward alone is not a target label: the R07 inference depends on a verified first successful departure from the initial state, not a repeat, no-op, or rejected change. Live rewards and the grade are hidden, so do not spend calls probing for them. The supplied action space is empty; use these as decision and verification criteria rather than inventing commands.

Current observations and environment feedback always override this skill.