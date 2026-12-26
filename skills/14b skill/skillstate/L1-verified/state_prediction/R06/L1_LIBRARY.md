# L1 Skill Library

## R06-001

When action K1 is pressed, the rule 'if AB is absent, add AB' holds for 14 consistent cases but fails in 14 counterexamples where CD is added instead. This inconsistency suggests the rule lacks exceptions or additional conditions. The condition is AB's absence in the before state, but the effect (adding AB) is not reliably applied, as CD is added in some cases. The update is to add AB when absent, but this fails when CD is added instead, requiring further refinement to account for these discrepancies. No other conditions are observed to differentiate the groups, leaving the exact mechanism uncertain.

## R06-002

When action K2 is pressed, if the inspection pair CD has a direct track (i.e., a track between C and D exists), then add track BC to the map. This rule applies because in all observed transitions, pressing K2 added BC only when CD was already present (direct), and no cases with CD being indirect or disconnected were found. The edit targets BC regardless of other tracks, as long as CD is direct.

## R06-003

When action K3 is pressed, the track BE is toggled: added if absent, removed if present. This rule applies regardless of the B-E relationship (direct, indirect, or disconnected). All other tracks remain unchanged. The initial rule was incomplete, as counterexamples showed BE removal when present, requiring a toggle mechanism. The condition for the update is the presence of BE in the 'before' state: if present, it is removed; if absent, it is added. Other tracks are unaffected.

## R06-004

When the inspection pair AB has an indirect relationship (connected via other stations but not directly), pressing K1 adds the track CD. This is inferred from all observed transitions where K1 added CD only when A and B were indirectly connected, with no direct AB track but a path through other stations.

## R06-005

When action K2 is pressed, if the inspection pair CD is disconnected (no direct track between C and D) and track DE is not already present, add track DE. This rule applies when the before state lacks CD and DE, ensuring DE is added only when absent, as observed in transitions where DE is newly introduced upon K2 activation but not when DE already exists. Cross-feedback counterexamples show DE is omitted when already present, aligning with this condition.

## R06-006

When the action is K2 and the relationship between the inspection pair CD is disconnected (i.e., no direct track CD exists), pressing K2 removes the track AC if it is present. This rule is inferred from consistent removal of AC in 9 transitions where CD is disconnected, but 4 counterexamples show AC remains or DE is added instead. The rule targets AC specifically when CD is disconnected, but exceptions suggest additional unobserved conditions may influence the edit, such as the presence of other tracks or alternative operations when AC is absent. The core condition remains: if CD is disconnected, remove AC if present.

## R06-007

When the inspection pair for action K3 (BE) is disconnected and track AD is present, pressing K3 removes AD. This rule holds for 13 consistent cases where AD is removed under these conditions, but counterexamples show AD may remain even when BE is disconnected and AD exists, or AD may be removed when BE is connected, indicating the rule requires both BE's disconnection and AD's presence for accuracy. The condition is validated when BE is disconnected and AD exists, but exceptions arise when BE is connected or AD is absent, leaving unobserved cases uncertain.

## R06-008

When the inspection pair AB is direct (i.e., track AB is present), pressing K1 removes the track AE. This is observed in all transitions where AB is present in the before state, leading to AE's removal in the next_state. The condition is testable by checking if AB exists in the before state, and the operation is to remove AE if the condition is met.

## R06-009

When action K3 is pressed, if the track BE is present in the before state, it is removed. This rule applies when the inspection pair BE (for K3) exists in the current state, and the operation targets the exact track BE for removal, leaving all other tracks unchanged.
