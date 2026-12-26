# L1 Skill Library

## R12-001

When action K1 is performed, if the inspection pair AB has an indirect relationship (i.e., no direct track but connected via other stations), then the track AB is added to the state. This is determined by observing that in all provided before states where K1 was applied, AB was absent but A and B were connected through other stations, leading to the addition of AB upon pressing K1.

## R12-002

When the inspection pair for action K3 (BE) is in a direct relationship (i.e., a track directly connects B and E), pressing K3 adds the track AD. This is observed in all transitions where BE is present in the before state, leading to AD being added in the next state regardless of other tracks, as the condition (direct BE) is met.

## R12-003

When action K1 is pressed, if the inspection pair AB is disconnected (no direct or indirect route exists between A and B), add the track AE to the map. This rule applies to all observed transitions where pressing K1 results in adding AE, regardless of other tracks present, as long as the initial state satisfies the disconnected condition for AB.

## R12-004

When action K3 is pressed, if the inspection pair BE is disconnected (no route connects B and E), the track BD is added to the map. This rule applies regardless of other tracks present, as long as BE is disconnected, resulting in BD being added in the next state. The counterexample does not contradict this rule because the condition (BE disconnected) was not met in that case, and the addition of AD instead of BD suggests alternative rules may apply when BE is connected, which remain unobserved.

## R12-005

When action K2 is pressed, the track CD is toggled: if present in the before state, it is removed; if absent, it is added. This rule applies regardless of other tracks, ensuring CD's presence/absence is inverted with each press. The condition is based on CD's presence in the before state, and the operation is to add or remove CD accordingly. This explains both the positive examples (CD added when absent) and counterexamples (CD removed when present), as the rule explicitly covers both scenarios.

## R12-006

When the inspection pair CD is in an indirect relationship (connected through other stations), pressing K2 removes track AC if it exists in the before state. This is observed in all transitions where CD is indirectly connected and AC is present, leading to its removal in the next state.

## R12-007

When the inspection pair AB is in a direct relationship (i.e., track AB is present in the before state), pressing K1 removes the track BE. This rule applies to all observed transitions where the before state contains AB, leading to the removal of BE upon K1 activation, regardless of other tracks present.

## R12-008

When action K2 is performed, if the track CD is present in the before state, it is removed; otherwise, no change occurs. The removal of CD is the only modification, with all other tracks remaining unchanged.

## R12-009

When the action is K3 and the relationship between stations B and E is indirect (connected through other stations but not directly), pressing the button removes the track CE from the map if CE exists in the current state. This rule applies consistently across all observed transitions where the inspection pair BE is indirectly connected and CE is present, resulting in its removal. Counterexamples arise when CE is absent (removal impossible) or remains after the action, indicating the rule requires CE's presence for the edit to occur. The condition on `before` states that CE must be present for the removal to happen, distinguishing valid cases from those where the update fails due to missing CE or unintended additions.
