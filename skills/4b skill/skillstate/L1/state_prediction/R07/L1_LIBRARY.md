# L1 Skill Library

## R07-001

When the inspection pair AB is disconnected (no direct track between A and B), pressing K1 adds the track AC. The next state includes AC, and all other tracks remain unchanged.

## R07-002

When the inspection pair CD is disconnected, pressing K2 adds the track BE to connect them indirectly through other stations.

## R07-003

When the action is K3, check if the before state does not contain the track BE. If not, add BE to the state. Otherwise, leave the state unchanged.

## R07-004

The action K1 adds the track CE when the inspection pair AB is directly connected, as verified by the consistent presence of AB in all pre-press states where CE is added.

## R07-005

When the inspection pair BE is not directly connected (indirect or disconnected), the action K3 adds the track DE to the map. The next state includes DE if B and E are not directly linked, otherwise DE remains unchanged.

## R07-006

When the inspection pair BE is directly connected, the action K3 removes the track AB.

## R07-007

When the action is K2 (CD), the system removes the track AD from the map if it exists in the current state, leaving all other tracks unchanged.

## R07-008

The action K1 removes the track BD from the map if it is present in the before state. The rule is triggered when BD exists in the current state, resulting in its removal and the next state excluding BD.

## R07-009

When the action is K2, remove the track CD if it exists in the current state. Otherwise, leave it unchanged. The next state includes all tracks from the before state except CD, which is removed if present.
