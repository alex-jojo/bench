# L1 Skill Library

## R03-001

The action K1 adds the track AC when the inspection pair is AB. This is determined by observing that in all transitions, the added track is AC, regardless of the before state. The rule is triggered by the action K1 and adds AC to the map, leaving other tracks unchanged.

## R03-002

When the inspection pair is CD, the action adds the track AE, connecting C to E, which indirectly links C and D through E if they were previously disconnected.

## R03-003

The action K2 adds the track CD if it is not already present in the before state. When CD is absent, pressing K2 introduces it; otherwise, the state remains unchanged. The rule is triggered by the absence of CD in the initial configuration, ensuring CD is added exactly once per press when not already present.

## R03-004

The action K3 (BE) adds the track DE when the stations B and E are disconnected. The pre-press relationship for BE is 'disconnected', as evidenced by transitions where B and E have no direct or indirect connection before the edit. The rule is: if BE is disconnected, add DE; otherwise, no change.

## R03-005

The action K1 (AB) removes the track AD when AB is present in the before state. The next state is the before state with AD removed, regardless of other tracks, as long as AB is present.

## R03-006

The action K3 (pair BE) removes the track BC when BE is disconnected. The rule is: if BE is disconnected (no direct track between B and E), then BC is removed. This is determined by observing that in all transitions where BE is absent (disconnected), BC is removed, while other tracks remain unchanged.

## R03-007

When the inspection pair CD is in an indirect relationship (no direct track between C and D, but connected via other stations), the action removes the track BD.

## R03-008

The action K1 removes the track BE when the stations A and B are indirectly connected. This is determined by observing that in all transitions where BE is present in the before state, it is removed in the next state, indicating a consistent effect of removing BE when the relationship between A and B is indirect.

## R03-009

When the action is K3, the track BE is removed from the map if it exists in the current state. Otherwise, the track map remains unchanged.
