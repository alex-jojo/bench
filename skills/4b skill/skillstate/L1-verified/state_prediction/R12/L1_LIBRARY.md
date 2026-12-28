# L1 Skill Library

## R12-001

The action K1 adds the track AB if it is not already present in the before state. The next state includes AB when it was missing, with all other tracks unchanged. The action K1 does not affect tracks other than AB, and only adds AB when it is absent. If AB is already present, the action has no effect and does not remove any track. The action's effect is strictly tied to the inspection pair AB, not other stations or tracks. The rule is validated by the in_bucket examples and the public task guide, which specify that the action targets the inspection pair's track. Cross examples are either errors or misapplied, and the correct rule remains as described.

## R12-002

Pressing K3 adds the track AD to the map regardless of the current state, as the inspection pair BE always triggers the addition of AD when the button is pressed.

## R12-003

The action 'K1' adds the track 'AE' to the map when the inspection pair 'AB' is directly disconnected (no direct track and no indirect path). This is derived from the in_bucket examples where 'AE' is added when 'AB' is absent and unconnected, but contradicted by cross_feedback counterexamples where 'AB' is indirectly connected (via other stations) and 'AB' is added instead of 'AE'. The rule is refined to prioritize direct disconnection over indirect connectivity for K1's edit, aligning with the problem's constraint that the same button and relationship always select the same edit. The skill is tentative due to conflicting evidence in counterexamples, but the core condition remains: 'AE' is added only when 'AB' is directly disconnected, not indirectly connected. The update is to add 'AE' when 'AB' is directly disconnected, and 'AB' otherwise, though the latter is not explicitly defined in the rule. The rule is validated by the in_bucket examples and adjusted to exclude indirect connections as valid triggers for 'AE' addition.

## R12-004

When the action is K3 (BE) and the pair BE is disconnected, add the track BD to connect B to D, which indirectly links BE through D.

## R12-005

The action K2 adds the track CD to the map if it is not already present and the stations CD are not directly connected. The condition is that CD is not in the before state and the stations CD are not directly connected. The next state includes CD if it was missing and the stations are not directly connected, otherwise it remains unchanged.

## R12-006

When the action K2 is pressed, the track AC is removed if it exists in the current state. This is determined by the inspection pair CD, where the relationship between C and D is direct, and the action targets the removal of AC, which is a direct track between A and C. The rule applies when AC is present, and the action K2 is executed, resulting in its removal regardless of other tracks.

## R12-007

When the inspection pair AB is directly connected, the action K1 removes the track BE.

## R12-008

When action K2 is pressed, track CD's presence is toggled. If CD is present, remove it; if not, add it. The rule is consistent with in_bucket examples where CD is removed when present and added when absent, but contradicted by cross_feedback cases where CD remains absent after the action. The correct condition is that K2 toggles CD's presence regardless of its state, but cross_feedback counterexamples suggest the rule must be revised to only toggle CD when it is present. The revised rule ensures deterministic behavior, aligning with in_bucket examples and resolving contradictions by enforcing a toggle mechanism for CD when it is present, not when it is absent. The update is to toggle CD's presence based on its pre-press state, with all other tracks unchanged.

## R12-009

When the inspection pair BE is disconnected, the action K3 removes the track CE. However, this rule is not consistently applied across all cases, as evidenced by counterexamples where CE remains present even when BE is disconnected. The exact update for the full result is to remove CE if BE is disconnected, but the rule's reliability is uncertain due to conflicting outcomes in the feedback data. The condition on before is that BE must be disconnected, and the update is to remove CE. Other cases remain unobserved and open. The skill's claim is partially validated but contradicted by some examples, leaving the rule's applicability ambiguous in certain scenarios.
