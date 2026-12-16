# L1 Skill Library

## R12-001

The action K1 toggles the presence of the track AB. If AB is not present in the before state, pressing K1 adds it; if AB is already present, pressing K1 removes it. This rule is consistent with the positive examples where AB is added when absent and removed when present, while counterexamples suggest deviations due to other unobserved factors or constraints not specified in the task.

## R12-002

When the before state includes the track BE, pressing K3 adds the track AD. Otherwise, no change.

## R12-003

When pressing K1 (AB), if the before state contains any track involving station E, then the next state adds the track AE. Otherwise, no change occurs.

## R12-004

When the action is K3, the track BD is added to the map, regardless of the existing tracks. This rule applies because all observed transitions with K3 as the action result in BD being added, indicating a direct addition of this specific track without dependency on the current state.

## R12-005

When the inspection pair CD is disconnected, pressing K2 adds the CD track. The next state includes CD and all existing tracks from the before state, maintaining other tracks unchanged.

## R12-006

When the action is K2, the next state is the current state with the track AC removed if it exists, otherwise unchanged.

## R12-007

When the action is K1 and the track BE exists in the before state, remove BE from the track map. Otherwise, leave the track map unchanged.

## R12-008

When the action K2 is applied, if the track CD is present in the current state, it is removed. Otherwise, the state remains unchanged. However, in cases where CD is absent, pressing K2 may also add CD, contradicting the rule. This inconsistency suggests the rule is incomplete or flawed, but the core behavior of removing CD when present is consistently observed in positive examples. The cross-feedback counterexamples indicate an unexplained addition of CD when absent, which remains unaccounted for in the rule. Thus, the skill's primary condition holds, but additional factors may influence the outcome when CD is absent. The exact update depends on the presence of CD: if present, remove it; if absent, no change (though some instances show CD being added, which is unresolved).

## R12-009

When the action is K3 and the track CE exists in the before state, remove CE. Otherwise, leave the track unchanged.
