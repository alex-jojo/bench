# L1 Skill Library

## R10-001

When the action K1 is pressed, if the track AB is not present in the current state, add AB to the track map. Otherwise, leave the track map unchanged.

## R10-002

When the action K3 is pressed and the before state contains the track BE, add the track AC to the map. Otherwise, no change occurs. However, when BE is not present, pressing K3 may also add BE, which contradicts the rule and indicates uncertainty in the behavior for absent BE cases. The rule is consistent with in_bucket examples but fails in cross_feedback scenarios where BE is absent, suggesting incomplete or inconsistent behavior for those cases. The exact update remains uncertain for states without BE, as the system may introduce BE or other tracks unpredictably, violating the 'no change' condition. The skill applies only to states where BE is present, with other cases left unobserved due to conflicting evidence.

## R10-003

When pressing K2, if the current track set contains CD, remove it; otherwise, add BC. This rule ensures CD is toggled while preserving all other tracks, modifying the map exactly once per action.

## R10-004

When the action K1 is pressed, the track BD is added. This rule applies when the inspection pair AB is selected, and the action results in adding the track BD regardless of the current state. The relationship between A and B is classified as direct, indirect, or disconnected, but the edit always adds BD.

## R10-005

When the action is K3 and the before state does not include the track BE, the next state adds the track BE, keeping all other tracks unchanged.

## R10-006

When the action K3 is pressed and the track AD exists in the before state and the track BE does not exist, remove AD from the track map. This rule applies exclusively when these conditions are met, ensuring its removal while preserving all other tracks.

## R10-007

When K1 is pressed, if the track AB is present in the current state, remove the track AE from the track list.

## R10-008

When the action is K2 and the before state contains the track CD, the next state is the current state with CD removed. All other tracks remain unchanged.

## R10-009

When the action is K2 and the before state contains DE, the next state removes DE. Otherwise, the state remains unchanged. The inspection pair CD determines the relationship but does not affect the track modification rule for K2.
