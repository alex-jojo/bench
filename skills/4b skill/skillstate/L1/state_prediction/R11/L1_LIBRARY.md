# L1 Skill Library

## R11-001

The action K3 (pair BE) adds track AC when the relationship between B and E is indirect. This is determined by the transitions where BE is present (direct) but AC is added, indicating the rule applies to indirect connections. The edit targets AC regardless of the current state, as the same button and relationship always select the same edit.

## R11-002

The action K3 adds track AE when stations B and E are disconnected. The rule tests if the inspection pair BE is disconnected in the before state. If so, AE is added to connect them, while other tracks remain unchanged.

## R11-003

The action K1 adds the track BE to the map if the inspection pair AB is indirectly connected. This is determined by checking if there is no direct track between A and B but they are connected through other stations. When this condition is met, BE is added; otherwise, the map remains unchanged.

## R11-004

When the action is K2 and the track CD is not present in the before state, add the track CD to the next state.

## R11-005

When the inspection pair CD is disconnected, the action K2 adds the track DE to connect them via E.

## R11-006

The action 'K1' removes the track AB if the stations A and B are directly connected. The rule is triggered when the inspection pair AB is directly connected (i.e., a track exists between A and B) before the action, resulting in the removal of that track in the next state.

## R11-007

When the action is K2 and the track AD is present in the before state, remove the track AD. Otherwise, no change.

## R11-008

When the relationship between stations A and B (inspection pair K1) is indirect, pressing action K1 removes the track CD from the map.

## R11-009

The action K3 (BE) removes the track CE if stations B and E are connected (directly or indirectly) in the current map. If B and E are disconnected, CE remains unchanged.
