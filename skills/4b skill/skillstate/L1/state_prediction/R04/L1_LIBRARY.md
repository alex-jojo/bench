# L1 Skill Library

## R04-001

The action 'K1' adds the track AB to the map if it is not already present in the before state. The rule is triggered when the inspection pair AB is not directly connected (i.e., AB is absent in the track list), resulting in the addition of AB to the track list in the next state.

## R04-002

The action K3 (BE) adds the track AC when the stations B and E are indirectly connected. If the relationship between BE is indirect, the edit adds AC; otherwise, it leaves tracks unchanged. The rule is triggered by the indirect connection status of BE, adding AC to direct their link.

## R04-003

The action K2 adds the track CD to the map if the stations C and D are disconnected (no direct track exists between them). The rule checks the relationship of the inspection pair CD before the press: if it is disconnected, CD is added; otherwise, no change occurs.

## R04-004

The action K1 adds the track CE if, in the before state, stations C and E are connected through existing tracks (directly or indirectly). When this condition is met, CE is added to the map; otherwise, no change occurs.

## R04-005

When the action K3 is performed, if stations B and E are disconnected in the current state, the track DE is added to the map. The next state includes DE, with all other tracks remaining unchanged.

## R04-006

When action K2 (CD) is pressed, if the relationship between CD is direct, remove the track AB. The next state is computed by removing AB from the current state's tracks, preserving all other tracks.

## R04-007

When the action is K1 (for stations AB), the relationship between A and B is direct, and the edit is to remove the track AD. This is determined by checking if AB exists directly, and if so, AD is removed. The rule is: if the relationship between A and B is direct, remove AD; otherwise, no change.

## R04-008

The action K2 (CD) removes the track BD when the inspection pair CD is indirectly connected through other stations, as determined by the presence of an intermediate track (like BD) in the before state.

## R04-009

The action 'K3' removes the track 'BE' if it exists in the before state. The rule is triggered when the action is K3 and 'BE' is present in the before state, resulting in the removal of 'BE' from the track map.
