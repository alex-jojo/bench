# L1 Skill Library

## R06-001

When the before state does not contain the track AB, pressing K1 adds the track AB. All other tracks remain unchanged. If AB is already present, pressing K1 has no effect on tracks, but other changes may occur independently. The rule applies only to the AB track, and other modifications are not governed by this action's logic. Uncertainty remains about how K1 affects the map when AB is present, as some counterexamples show track removals unrelated to AB, which are not explained by this rule.

## R06-002

When the before state contains the track CD, pressing K2 adds the track BC. Otherwise, the effect is unspecified and not determined by this rule.

## R06-003

When the action is K3 and the track BE is not present, add the track BE to the map.

## R06-004

When the action is K1 and the track CD is not present in the before state, the next state includes CD added. Otherwise, CD is removed.

## R06-005

When action K2 is pressed, the system adds a track connected to the inspection pair CD, but the specific track varies based on the current state. This is evidenced by consistent additions of DE in some cases and modifications of other tracks (e.g., BC, AC) in others. The rule is not deterministic, as counterexamples show track additions/removals unrelated to CD, contradicting claims of fixed behavior. The effect depends on existing tracks, with K2 modifying tracks connected to C or D, sometimes adding DE and sometimes altering other connections.

## R06-006

When the action is K2 and the track AC is present in the before state, the next state removes AC. Otherwise, the next state remains unchanged. This rule applies specifically to the removal of AC when K2 is pressed, based on the observed transitions where AC is consistently removed in all cases where it exists in the before state.

## R06-007

When the action K3 is pressed and the track AD is present in the before state, remove the track AD. Otherwise, leave the state unchanged.

## R06-008

When the action is K1 and the before state contains AB, remove AE. If AB is not present, add AB. Otherwise, leave all tracks unchanged.

## R06-009

When the action is K3, if the before state contains the track BE, remove BE from the track list; otherwise, leave the track list unchanged.
