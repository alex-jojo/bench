# L1 Skill Library

## R01-001

When the before state does not contain the track CD, pressing K2 adds the track AD. Otherwise, no change. However, this rule is contradicted by multiple counterexamples where CD is absent but AD is not added, and other tracks are modified instead. The exact condition for AD addition remains uncertain due to inconsistent behavior in cross_feedback cases.

## R01-002

When the action is K1 and the before state does not contain the track AE, the next state adds AE. This rule is supported by in_bucket examples but contradicted by cross_feedback cases where AE is absent before K1 and remains absent after. The rule applies when AE is not present, but exceptions exist where AE is not added despite the condition, suggesting additional factors may influence the outcome.

## R01-003

When the action is K2 and the inspection pair is CD, the next state adds the track BC. This rule applies when the inspection pair is CD and the action is K2, adding BC regardless of the current state.

## R01-004

When the action is K3 and the before state does not include the track BE, the next state adds BE. Otherwise, the track BE is removed. The exact update is determined by checking the presence of BE in the before state, and the rest of the tracks remain unchanged.

## R01-005

Pressing K1 removes the track AB if it exists in the before state. The rule applies when AB is present, and the next state is the before state with AB removed, leaving all other tracks unchanged.

## R01-006

When the action is K2, the rule is to remove the track AC if it exists in the before state. The condition is that AC is present, and the next state is the before state minus AC. This applies consistently across all observed transitions where K2 is pressed and AC is present, ensuring the exact track removal as demonstrated.

## R01-007

Pressing K3 toggles the presence of the track BE: if BE exists in the before state, it is removed; if BE does not exist, it is added. All other tracks remain unchanged.

## R01-008

When the action is K1 and the track CD is present in the before state, the next state removes CD. All other tracks remain unchanged. This rule applies when the inspection pair AB is selected, and the condition is that CD exists in the current state before the action.

## R01-009

When the action is K3, if the track DE is present in the before state, remove it from the track map.
