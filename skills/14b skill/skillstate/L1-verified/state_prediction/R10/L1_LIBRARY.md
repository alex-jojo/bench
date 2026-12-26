# L1 Skill Library

## R10-001

When the inspection pair AB is not present in the before state, pressing K1 adds the track AB. This is supported by consistent examples where AB is absent in the initial state and subsequently added. Counterexamples involve cases where AB is present or other tracks are modified, which fall outside the rule's scope as the skill only specifies adding AB when missing. The rule does not address removals of other tracks when AB is present, leaving those cases unobserved.

## R10-002

When the action K3 is pressed, if the inspection pair BE is direct (i.e., a track between B and E exists) and the track AC is not present in the current state, then add the track AC. This rule applies when the inspection pair is direct and the target track AC is absent, ensuring the addition of AC upon pressing K3.

## R10-003

When the action is K2 (CD), if the inspection pair CD is disconnected (no direct or indirect connection between C and D), the system adds the track BC. This is determined by checking the connectivity between C and D in the before state. If they are disconnected, BC is added to the map, regardless of other tracks, as observed in all transitions where the effect includes adding BC.

## R10-004

When the action is K1 and the track BD is not present in the before state, pressing K1 adds BD to the state. This rule applies if the before state does not contain BD, regardless of the relationship between the inspection pair AB. The edit targets BD, adding it if absent, and leaving other tracks unchanged.

## R10-005

When action K3 is pressed, if the track BE is not present in the before state and station B is connected to the rest of the network (via existing tracks), then BE is added to the next state. This rule explains the 15 consistent cases where BE was added after K3, as B was connected in those states. However, in 14 counterexamples, B was isolated (no existing tracks connected to B), so BE remained absent despite K3 being pressed. The distinction lies in B's connectivity: BE is added only when B is part of the connected network, ensuring the action's effect aligns with the observed outcomes.

## R10-006

For action K3, if the inspection pair BE is disconnected (no route between B and E), remove track AD from the state. This rule applies when BE's relationship is disconnected, as observed in all transitions where AD was removed upon pressing K3. The condition is testable by checking connectivity between B and E in the before state; if disconnected, AD is removed if present, otherwise no change.

## R10-007

When the inspection pair AB is direct (track AB exists), pressing K1 removes the track AE. This is inferred from all observed transitions where AB is present in the before state, and AE is consistently removed upon pressing K1, indicating a direct relationship condition triggers the removal of AE regardless of other tracks.

## R10-008

The action K2 removes the track CD if it is present in the before state (i.e., the inspection pair CD is direct). This is determined by checking if CD exists in the current state; if so, it is removed, leaving all other tracks unchanged. The condition is that the inspection pair CD is direct (CD is present), and the effect is to remove CD from the state. Other cases, such as when CD is not present (indirect or disconnected), are not covered by this rule and may have different outcomes.

## R10-009

When the inspection pair CD has an indirect relationship (i.e., C and D are connected through other stations but not directly), pressing K2 removes the track DE. This rule applies because all observed transitions involving K2 occur when C and D are indirectly connected, and the effect is the removal of DE, leaving all other tracks unchanged.
