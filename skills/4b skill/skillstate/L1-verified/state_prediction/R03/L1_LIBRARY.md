# L1 Skill Library

## R03-001

The action K1 adds the track AC when the inspection pair is AB. This is determined by observing that in all transitions where the inspection pair is AB, the added track is AC, regardless of the before state. The rule is triggered by the action K1 and adds AC to the map, leaving other tracks unchanged. Counterexamples in cross_feedback suggest inconsistencies, but the in_bucket examples consistently support this rule. The condition is that the inspection pair must be AB, and the update is adding AC. Other cases remain unobserved and open due to conflicting evidence in cross_feedback. The skill's claim aligns with in_bucket examples, while cross_feedback may involve unaccounted factors or errors in next_state recordings. The rule is applied as: when K1 is used with inspection pair AB, AC is added to the map, preserving other tracks.

## R03-002

When the inspection pair is CD, the action adds the track AE, connecting C to E, which indirectly links C and D through E if they were previously disconnected.

## R03-003

The action K2 adds the track CD if it is not present in the before state. When CD is absent, pressing K2 introduces it; otherwise, the state remains unchanged. The rule is triggered by the absence of CD in the initial configuration. However, cross-feedback examples show contradictions where CD is absent but not added, indicating the rule may not fully align with observed behavior. The correct condition is that K2 adds CD when it is not present, but other tracks (e.g., AE) may be added in some cases, violating the strict 'only CD' rule. The action's pre-press relationship for CD is 'direct' if CD exists, 'indirect' if CD is absent but other tracks connect the stations, and 'disconnected' if no tracks connect them. The exact update is to add CD when absent, but the rule's applicability is uncertain due to conflicting evidence. The skill's rule is contradicted by observed effects in some cases, but the in_bucket examples support the core condition of adding CD when absent. The pre-press relationship for CD is determined by its presence, connectivity, or absence in the before state.

## R03-004

The action K3 (BE) adds the track DE only when B and E are disconnected (no direct or indirect connection). The pre-press relationship for BE is determined by checking if a path exists between B and E. If no path exists, DE is added; otherwise, no change. This rule is validated by the in_bucket examples and contradicted in cross_feedback cases where BE is connected, but the rule still applies, leading to incorrect outcomes. The skill's claim of 'disconnected' is invalid in these cases, indicating the rule is applied incorrectly. The correct condition is that DE is added only when BE is truly disconnected, as per the rule's logic, despite counterexamples showing the premise is flawed. The rule remains as described, with the understanding that the skill's evidence may be inconsistent with the data.

## R03-005

The action K1 (AB) removes track AD if AB is present in the before state. The relationship for AB is 'direct' (a direct track exists between A and B). The edit targets track AD, removing it if AB is present. This rule is validated by in_bucket examples where AB is present and AD is removed, but contradicted by cross_feedback cases where AB is absent and AD is still removed. The correct action is K1, condition: AB is present, update: remove AD. The rule is consistent with in_bucket examples but fails in cross_feedback, indicating uncertainty in the rule's generality.

## R03-006

The action K3 (pair BE) removes the track BC when BE is disconnected and BC exists in the before state. The rule is: if BE is disconnected (no direct track between B and E) and BC is present, then BC is removed. This is determined by observing that in all transitions where BE is absent (disconnected) and BC is present, BC is removed, while other tracks remain unchanged. The rule excludes cases where BC is not present or other tracks are added without explicit permission.

## R03-007

When the inspection pair CD is in an indirect relationship (no direct track between C and D, but connected via other stations), the action K2 (CD) removes the track BD. The rule applies only when CD is indirectly connected; if CD is directly connected, the action does not trigger BD removal. The exact update is to remove BD if CD is indirectly connected, preserving other tracks unchanged. This rule is validated in in_bucket examples where CD is indirectly connected, but counterexamples where CD is directly connected do not violate the rule since the condition is not met. The rule remains uncertain when CD's connectivity is ambiguous or when BD is absent before the action.

## R03-008

The action K1 removes the track BE when the stations A and B are indirectly connected. This is determined by observing that in all transitions where BE is present in the before state, it is removed in the next state, indicating a consistent effect of removing BE when the relationship between A and B is indirect.

## R03-009

When the action is K3, the track BE is removed from the map if it exists in the current state. Otherwise, the track map remains unchanged.
