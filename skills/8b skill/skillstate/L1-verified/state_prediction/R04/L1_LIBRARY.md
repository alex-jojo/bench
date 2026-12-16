# L1 Skill Library

## R04-001

When the action is K1 and the inspection pair AB is not present in the before state, the next state includes AB added. The rule adds AB if it is missing, otherwise no change. This applies when AB is absent, ensuring the track is created without altering other tracks.

## R04-002

When the action is K3 and the inspection pair BE is disconnected, the next state adds the track AC. Otherwise, no change.

## R04-003

When the action is K2 and the inspection pair CD is disconnected, the next state adds the track CD.

## R04-004

When the action is K1 and the before state contains the track AB, pressing the button adds the track CE. This rule applies because all observed transitions with K1 added CE when AB was present, indicating a direct dependency between the inspection pair AB and the target track CE. Other conditions are left open.

## R04-005

When the action is K3, if the before state does not contain the track DE, then add DE to the track map. However, this rule is contradicted by cross examples where DE remains absent despite the action, indicating an unobserved condition affecting the edit's application.

## R04-006

When the action is K2, if the before state contains the track AB, it is removed. Otherwise, no change occurs. This rule applies when the inspection pair for K2 (CD) is not directly involved, and the action's effect targets AB based on the observed changes in the state_diff. The condition testable on before is the presence of AB, and the next state is computed by removing AB if it exists.

## R04-007

When the action K1 is performed, if the track AD exists in the current state, it is removed. Otherwise, no change occurs. This rule applies when the inspection pair AB is selected and the before state includes AD, ensuring the track AD is removed while all other tracks remain unchanged.

## R04-008

When the action K2 is pressed and the track CD is not present, the track BD is removed from the map. If CD is present, the effect is unspecified and left open.

## R04-009

When the action is K3 and the before state contains the track BE, remove BE from the track list. Otherwise, leave the track list unchanged. However, if the before state lacks BE and the track list changes, the change must involve adding a track between stations not directly connected by BE, and the rule remains uncertain for such cases.
