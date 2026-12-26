# L1 Skill Library

## R07-001

When action K1 is pressed and the inspection pair AB is disconnected (i.e., no direct or indirect connection between A and B), the track AC is added to the map. This rule applies when the before state has no existing route between A and B, and the edit targets the addition of AC regardless of other tracks present.

## R07-002

When action K2 is pressed, if the inspection pair CD is disconnected (no direct or indirect route exists between C and D), the track BE is added to the map. This rule applies regardless of other tracks, as the presence of BE is the only change observed in all transitions where CD was not connected in the before state. The counterexample is invalid because the before state had a connected CD (via A or E), so the condition was not met, and the rule does not require BE to be added. The rule holds for all positive examples where CD was disconnected, and the observed addition of BE aligns with the condition.

## R07-003

When the action is K3 (inspection pair BE), if the relationship between B and E is indirect (connected via other stations but not directly), then add the track BE to the state. This rule applies when the before state's inspection pair (BE) is classified as indirect, and the operation is to add BE if it's not already present, leaving all other tracks unchanged.

## R07-004

When action K1 is pressed, if the inspection pair AB is in a direct relationship (i.e., the track AB exists in the before state), the track CE is added to the map. This rule applies consistently across all observed transitions where AB is present, resulting in CE being added without altering other tracks.

## R07-005

When the inspection pair for action K3 (BE) is disconnected, pressing K3 adds the track DE. This is determined by checking if there is no route connecting B and E in the before state; if so, the action adds DE regardless of other tracks, as seen in all provided transitions where BE was disconnected and DE was added upon pressing K3.

## R07-006

When the inspection pair for K3 (BE) is directly connected (i.e., the BE track exists in the before state), pressing K3 removes the AB track. This is observed in all transitions where K3 is pressed and AB is removed, as BE is present in the before state, indicating a direct relationship. The rule applies unconditionally in these cases, as the presence of BE directly correlates with the removal of AB.

## R07-007

When the inspection pair CD is in an indirect relationship (C and D connected via other stations but no direct track), pressing K2 removes the track AD. This rule applies only when CD is indirectly connected, ensuring AD's removal. Counterexamples where CD is directly connected (CD present) do not trigger AD removal, as the condition explicitly requires an indirect CD relationship. The rule is consistent with 14 observed transitions and contradicted by 3 counterexamples where CD was directly connected but AD was removed, violating the condition.

## R07-008

When the inspection pair AB has an indirect relationship (i.e., A and B are connected via other stations but not directly), pressing K1 removes the track BD. This rule applies because all observed transitions where K1 was pressed involved removing BD when AB was indirectly connected, while direct or disconnected relationships did not trigger this edit.

## R07-009

When the inspection pair for action K2 (CD) is in a direct relationship (i.e., the track CD is present in the before state), pressing K2 removes the CD track. This applies regardless of other connections between C and D. All other tracks remain unchanged.
