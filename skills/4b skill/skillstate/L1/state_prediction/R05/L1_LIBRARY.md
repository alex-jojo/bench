# L1 Skill Library

## R05-001

When the action is K1, the track AB is added to the map. The pre-press relationship for AB is 'disconnected' if it is not present, and 'direct' if it is already present. The next state is the before state with AB explicitly added, regardless of its prior presence, as the action consistently adds AB.

## R05-002

When the inspection pair CD is indirectly connected (i.e., connected through another station), pressing K2 adds the track BC. This is determined by checking if C and D are reachable via a path other than a direct track in the before state.

## R05-003

The action K3 adds the track BE if the inspection pair BE is disconnected. Otherwise, it removes the track BE.

## R05-004

When the inspection pair BE is disconnected, the action K3 adds the track CE to the map.

## R05-005

When the inspection pair AB is directly connected (i.e., AB is present in the before state), the action K1 adds the track DE to the map. The next state includes all tracks from the before state plus the newly added DE.

## R05-006

The action K1 (AB) removes the track AC if it exists in the current state. Before the action, the inspection pair AB is classified as disconnected because there is no direct track between A and B, and no other tracks connect them. The rule is: if the track AC is present, remove it; otherwise, no change. This applies when the inspection pair AB is disconnected.

## R05-007

When action K2 is pressed, if the track AE exists in the current state, it is removed. The next state is the before state minus AE. This rule applies when AE is present, otherwise no change occurs.

## R05-008

When the action K3 is performed, if the track BD is present in the before state, it is removed. The relationship for the inspection pair BE is indirect when BD is present, and the action removes BD.

## R05-009

The action K2 removes the track CD from the map if it is present in the current track list. The rule applies when the inspection pair CD exists in the before state, resulting in its removal from the next state.
