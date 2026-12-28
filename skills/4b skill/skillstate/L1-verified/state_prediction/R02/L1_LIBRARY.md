# L1 Skill Library

## R02-001

Pressing K1 (AB) adds the track AB if stations A and B are indirectly connected (i.e., no direct track exists but are reachable via other stations). Otherwise, the track remains unchanged.

## R02-002

When the action is K2 (CD), the edit is to add track BC. The next state must include BC and retain all prior tracks, excluding any modifications to other connections. The condition is that the inspection pair is CD, and the edit is to add BC. This rule ensures BC is added without altering existing tracks, resolving discrepancies in counterexamples where BC is missing or other tracks are removed. The rule is consistent across all observed transitions where K2 is executed, ensuring BC addition without affecting prior connections.

## R02-003

The action 'K3' adds the track 'BE' if the pair 'BE' is disconnected (no direct track and no indirect path) in the before state. This is determined by checking if 'BE' is not present and not reachable via other tracks. The next state includes 'BE' added to the before state's tracks, maintaining all other tracks unchanged. Cross-feedback counterexamples show that when 'BE' is disconnected, 'DE' is added instead, but this violates the rule. The correct condition is that 'K3' adds 'BE' only when 'BE' is disconnected, not other tracks. The pre-press relationship for 'BE' is 'disconnected' when no direct track exists between B and E, and the action adds 'BE' in such cases. The rule must ensure 'BE' is added when disconnected, not other tracks like 'DE'.

## R02-004

When the inspection pair is AB and the relationship is direct (i.e., AB is directly connected by a track), the action K1 adds the track CD to the map. This is determined by checking if AB is present as a direct track in the before state, which triggers the addition of CD in the next state.

## R02-005

When the action is K3, add the track DE to the map regardless of the relationship of the inspection pair BE, as the observed effect consistently adds DE in all transitions regardless of the state of BE's connectivity.

## R02-006

When the inspection pair CD is disconnected (no direct track between C and D) and the track AD is present, the action removes the track AD. This is determined by checking if CD is directly connected (present as a track) in the before state; if not, and AD is present, AD is removed. However, the rule fails in cases where CD is connected or AD is not present, indicating ambiguity in the condition's application. The exact update is to remove AD when CD is disconnected and AD is present, but the rule's validity is uncertain when CD is connected or AD is absent in the before state.

## R02-007

When the action is K3 (BE) and the inspection pair BE is directly connected (i.e., BE is present in the before state), remove the track AE. This rule is validated by consistent examples where BE's presence before the press ensures AE's removal, while counterexamples (where BE is absent) do not trigger the rule, as AE remains unchanged. The rule is strictly conditional on BE's pre-press connectivity, aligning with observed transitions and rejecting claims that AE removal occurs when BE is not present. The exact update is to remove AE if BE is directly connected before the press, preserving unaffected tracks.

## R02-008

When the action is K2 (CD) and the inspection pair CD is a direct track (i.e., present in the before state), the next state removes CD. This is confirmed by transitions where CD is removed whenever it exists in the before state, indicating the edit targets CD directly when it is a direct track.

## R02-009

When the relationship between stations A and B is disconnected, the action K1 removes the track CE from the map.
