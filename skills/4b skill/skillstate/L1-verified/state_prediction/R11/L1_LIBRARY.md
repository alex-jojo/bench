# L1 Skill Library

## R11-001

The action K3 (pair BE) adds track AC when the relationship between B and E is indirect. This is determined by the transitions where BE is present (direct) but AC is added, indicating the rule applies to indirect connections. The edit targets AC regardless of the current state, as the same button and relationship always select the same edit.

## R11-002

The action K3 adds track AE if and only if stations B and E are explicitly disconnected (no direct or indirect track connects them) in the before state. The rule strictly applies when BE is isolated, not indirectly connected via other stations. Counterexamples where AE is added when BE is connected (directly or indirectly) violate the condition. The update adds AE to directly connect BE when they are disconnected, leaving all other tracks unchanged.

## R11-003

The action K1 adds the track BE to the map if the inspection pair AB is indirectly connected. If AB is directly connected, the track AB is removed. Otherwise, the map remains unchanged. This is determined by checking if AB is indirectly connected (no direct track but connected via other stations) or directly connected (track AB exists). If AB is directly connected, AB is removed; if indirectly connected, BE is added; otherwise, no change occurs. The rule is validated by ensuring consistency with in_bucket examples and resolving contradictions in cross_feedback by explicitly defining removal of AB when directly connected.

## R11-004

When the action is K2 and the track CD is not present in the before state, add the track CD to the next state.

## R11-005

When the inspection pair CD is disconnected, the action K2 adds the track DE to connect them via E. If CD is connected, K2 adds CD instead of DE. This rule is derived from in_bucket examples and cross_feedback counterexamples, where CD's connection state determines the added track. The skill's original rule applies only when CD is disconnected, but cross_feedback shows K2 adds CD when connected, indicating the rule is conditional on CD's state. The exact update is to add DE if CD is disconnected, or CD if connected, preserving unaffected tracks. Other cases remain unobserved.

## R11-006

The action 'K1' removes the track AB if the stations A and B are directly connected. The rule is triggered when the inspection pair AB is directly connected (i.e., a track exists between A and B) before the action, resulting in the removal of that track in the next state.

## R11-007

When the action is K2 and the track AD is present in the before state, remove the track AD. Otherwise, no change.

## R11-008

When the relationship between stations A and B (inspection pair K1) is indirect, pressing action K1 removes the track CD from the map.

## R11-009

The action K3 (BE) removes the track CE if stations B and E are connected (directly or indirectly) in the current map. If B and E are disconnected, CE remains unchanged.
