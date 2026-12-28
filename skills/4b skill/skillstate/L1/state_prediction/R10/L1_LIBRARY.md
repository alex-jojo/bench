# L1 Skill Library

## R10-001

The action 'K1' adds the track AB if the stations A and B are disconnected. The relationship is determined by checking if there's no direct track (AB) and no indirect path between A and B in the before state. The next state includes AB added, with all other tracks unchanged.

## R10-002

When the action is K3 (BE), the system adds the track AC to the map. This is determined by the inspection pair BE, and the action always results in adding AC regardless of the current state.

## R10-003

When the action is K2 (CD) and the relationship between CD is indirect, the edit adds the track BC. This is determined by observing that BC is added in transitions where CD is disconnected, and the before state lacks BC. The rule applies when the inspection pair (CD) is indirectly connected, triggering the addition of BC to connect them through another station.

## R10-004

When the action is K1 (AB), add the track BD if it is not already present in the before state. This rule is based on the consistent addition of BD across all transitions where K1 is applied, indicating that BD's absence in the before state triggers the edit.

## R10-005

The action K3 adds the track BE when the pair BE is not directly connected in the before state. This is determined by checking if BE is absent from the before state's track list, indicating a disconnected or indirect relationship, and the action then adds BE to establish direct connectivity.

## R10-006

When the action K3 is pressed, if the relationship between stations B and E is indirect (no direct track and connected via other stations), the edit removes the track AD from the map. This is determined by the observed transitions where AD is removed whenever BE is indirectly connected, aligning with the rule that the same button and relationship always select the same edit.

## R10-007

When the action K1 is applied and the inspection pair AB is in a direct relationship (AB is present), the action removes the track AE, resulting in the next state being the before state without AE.

## R10-008

The action K2 removes the track CD if it exists in the current state. If CD is present in the 'before' state, it is removed in the next state; otherwise, no change occurs. This rule applies based on the presence of CD in the initial configuration.

## R10-009

When the inspection pair K2 (CD) is in an indirect relationship, the action removes the track DE. This is determined by observing that DE is removed in transitions where CD is connected via other stations (indirect) and DE is present. The rule applies when CD is indirectly connected, triggering the removal of DE, leaving other tracks unchanged.
