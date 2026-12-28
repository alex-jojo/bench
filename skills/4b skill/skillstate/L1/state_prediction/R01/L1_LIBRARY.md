# L1 Skill Library

## R01-001

When the inspection pair CD is disconnected, the action K2 adds the track AD to the map. This is determined by checking if CD has no direct track (disconnected), then adding AD as the edit. The next state includes AD in all transitions where CD is disconnected, with other tracks unchanged.

## R01-002

When the action is K1, add the track AE to the state if it is not already present, based on the inspection pair AB and the observed effect of adding AE in all transitions where it is absent.

## R01-003

When the action is K2 and the current state contains BD or BE, the next state adds BC. Otherwise, no change.

## R01-004

Pressing K3 adds the track BE to the map, regardless of the current state, as the same button and relationship always select the same edit.

## R01-005

The action K1 removes the direct track AB if it exists in the current state. The pre-press relationship for AB is direct, as the action targets the direct track between A and B, removing it when present.

## R01-006

When the inspection pair CD is directly connected (i.e., the track CD exists), pressing action K2 removes the track AC. This is determined by checking if the pair CD has a direct track before the action, and if so, the edit targets the track AC.

## R01-007

The action K3 (BE) removes the track BE if the stations B and E are indirectly connected (i.e., connected via other stations). When BE is a direct track (no intermediate stations), the action does not remove it. This is determined by the pre-press relationship: if BE is indirect, the track is removed; otherwise, it remains. The rule applies unconditionally based on the relationship before the press.

## R01-008

When the action K1 (AB) is pressed, the relationship between stations A and B is disconnected, leading to the removal of track CD. This is determined by the transitions where CD is removed when AB is disconnected, and the same edit (removing CD) consistently applies across all states where AB is disconnected.

## R01-009

The action K3 (pair BE) removes track DE when BE is indirectly connected. The relationship of BE before the press is 'indirect', as BE is connected via intermediate stations (e.g., B-D-E). The edit removes DE, which is part of the indirect path, to adjust the network state.
