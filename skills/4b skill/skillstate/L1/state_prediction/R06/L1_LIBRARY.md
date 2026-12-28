# L1 Skill Library

## R06-001

The action K1 adds the track AB if it is not present in the before state. Otherwise, the track remains unchanged. The relationship of the inspection pair AB is disconnected before the press, as AB is not present, and the action directly adds it to connect A and B.

## R06-002

When the action K2 (pair CD) is pressed, it adds the track BC. Before the press, CD is directly connected (direct relationship), so the edit adds BC to the map.

## R06-003

When the stations B and E are not directly connected (indirect or disconnected), the action K3 adds the track BE to the map. The next state is the before state with BE included.

## R06-004

When the inspection pair AB is disconnected (no direct track between A and B), the action K1 adds the track CD to the map.

## R06-005

When the action is K2 and the track DE is not present in the current state, add DE to the track list. Otherwise, leave the track list unchanged.

## R06-006

When the inspection pair CD is disconnected (no direct track and no indirect path), the action K2 removes the track AC from the map. This is determined by checking if CD is disconnected in the before state, which triggers the removal of AC regardless of other tracks, as long as AC exists in the before state.

## R06-007

When the action is K3 (inspection pair BE), the track AD is removed from the map. This rule applies universally for K3, as the same button and relationship always select the same edit. The next state is derived by removing AD from the before state, leaving all other tracks unchanged.

## R06-008

When the inspection pair AB is directly connected (i.e., the track AB exists in the current state), the action K1 removes the track AE. This is determined by checking if AB is directly connected before the action, and the edit targets AE specifically in this case.

## R06-009

When the action is K3 and the before state includes the pair BE, remove the track BE from the state.
