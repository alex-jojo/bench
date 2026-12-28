# L1 Skill Library

## R10-001

The action 'K1' adds the track AB if the stations A and B are disconnected in the before state. The relationship is determined by checking if there is no direct track (AB) and no indirect path between A and B. The next state includes AB added, with all other tracks unchanged. The rule is validated by ensuring that the action only adds AB when A and B are disconnected, and does not alter other tracks. Counterexamples in the feedback suggest that the rule may not always apply, but the skill remains consistent with the majority of in_bucket examples and the public task guide.

## R10-002

When the action is K3 (BE), the system adds the track AC to the map. This is determined by the inspection pair BE, and the action always results in adding AC regardless of the current state.

## R10-003

When the action is K2 (CD) and the inspection pair (CD) is disconnected, the edit adds the track BC. This is determined by observing that BC is added in transitions where CD is not present (disconnected), and the before state lacks BC. The rule applies when CD is disconnected, triggering the addition of BC to connect it through other stations. The condition is validated by in_bucket examples where CD is absent (disconnected) and BC is added, while cross_feedback counterexamples where CD is connected (direct or indirect) do not trigger BC addition. The rule is consistent with the in_bucket cases and contradicted by cross_feedback when CD is connected, confirming the condition is based on CD's disconnection state.

## R10-004

When the action is K1 (AB), add the track BD if it is not already present in the before state. This rule is based on the consistent addition of BD across all transitions where K1 is applied, indicating that BD's absence in the before state triggers the edit.

## R10-005

The action K3 adds the track BE when the pair BE is not in the before state's track list. This is determined by checking if BE is absent from the before state's track list, indicating a disconnected or indirect relationship, and the action then adds BE to establish direct connectivity. However, the rule must also exclude cases where BE is already present, as evidenced by counterexamples where BE is in the before state but the action adds a different track (e.g., AC). The correct condition is that K3 adds BE only when BE is not in the before state's track list, ensuring the pair is disconnected or indirect, and the action adds BE to connect them directly. This aligns with in_bucket examples where BE is absent and added, but contradicts some cross_feedback cases where BE is absent but not added, suggesting ambiguity in the rule's application when multiple tracks are present. The rule must prioritize BE's absence and the pair's disconnected state to trigger the edit, even if other tracks are altered in some cases. The action is K3, the condition is that BE is not in the before state's track list, and the exact update is to add BE to the track list. Other cases remain open.

## R10-006

When the action K3 is pressed, if the relationship between stations B and E is indirect (no direct track and connected via other stations), the edit removes the track AD from the map. This is determined by the observed transitions where AD is removed whenever BE is indirectly connected, aligning with the rule that the same button and relationship always select the same edit.

## R10-007

When the action K1 is applied, if the inspection pair AB is directly connected (AB is present), the action removes the track AE. If AB is not directly connected (indirect or disconnected), the action adds the track AB. The pre-press relationship for AB is determined by its presence (direct) or absence (indirect/disconnected). This rule aligns with in_bucket examples where AB's presence triggers AE removal and cross_feedback cases where AB's absence triggers AB addition, despite conflicting claims in cross_feedback. The rule is consistent with 11 in_bucket examples and 3 no_counterexample cases, with uncertain cases resolved by prioritizing observed behavior over unsupported claims.

## R10-008

The action K2 removes the track CD if it exists in the current state. If CD is present in the 'before' state, it is removed in the next state; otherwise, no change occurs. This rule applies based on the presence of CD in the initial configuration.

## R10-009

When the inspection pair K2 (CD) is in an indirect relationship, the action removes the track DE. This is determined by observing that DE is removed in transitions where CD is connected via other stations (indirect) and DE is present. The rule applies when CD is indirectly connected, triggering the removal of DE, leaving other tracks unchanged. However, the rule's necessity is challenged by counterexamples where CD is disconnected but DE is still removed, indicating the condition may require CD to be indirectly connected, not just any connection. The rule is validated in 14 consistent cases and contradicted in 0, but cross-feedback counterexamples (20) show DE is removed when CD is disconnected, suggesting the rule's condition must strictly require CD to be indirectly connected for DE removal. The exact update is to remove DE when CD is indirectly connected, with unaffected tracks remaining unchanged. Other cases remain unobserved and open. The pre-press relationship for K2 (CD) is indirect, and the action is to remove DE.
