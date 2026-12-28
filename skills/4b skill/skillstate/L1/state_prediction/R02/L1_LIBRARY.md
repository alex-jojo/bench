# L1 Skill Library

## R02-001

Pressing K1 (AB) adds the track AB if stations A and B are indirectly connected (i.e., no direct track exists but are reachable via other stations). Otherwise, the track remains unchanged.

## R02-002

When the action is K2 (CD), the edit is to add track BC. The next state is the before state with BC added, regardless of prior connections, as the rule consistently applies to all observed transitions where K2 is executed.

## R02-003

The action 'K3' adds the track 'BE' if the pair 'BE' is disconnected in the before state. This is determined by checking if 'BE' is not present in the current tracks, indicating no direct connection between stations B and E. The next state includes 'BE' added to the before state's tracks, maintaining all other tracks unchanged.

## R02-004

When the inspection pair is AB and the relationship is direct (i.e., AB is directly connected by a track), the action K1 adds the track CD to the map. This is determined by checking if AB is present as a direct track in the before state, which triggers the addition of CD in the next state.

## R02-005

When the action is K3, add the track DE to the map regardless of the relationship of the inspection pair BE, as the observed effect consistently adds DE in all transitions regardless of the state of BE's connectivity.

## R02-006

When the inspection pair CD is disconnected (no direct track between C and D), the action removes the track AD. This is determined by checking if CD is directly connected (present as a track) in the before state; if not, AD is removed.

## R02-007

When the action is K3 (BE) and the inspection pair BE is directly connected (i.e., BE is present in the tracks), remove the track AE from the map. This rule is triggered by the presence of BE in the before state, ensuring AE is removed when BE is directly connected, aligning with observed transitions where AE is removed in all cases BE is present.

## R02-008

When the action is K2 (CD) and the inspection pair CD is a direct track (i.e., present in the before state), the next state removes CD. This is confirmed by transitions where CD is removed whenever it exists in the before state, indicating the edit targets CD directly when it is a direct track.

## R02-009

When the relationship between stations A and B is disconnected, the action K1 removes the track CE from the map.
