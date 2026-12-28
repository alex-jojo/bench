# L1 Skill Library

## R06-001

The action K1 adds the track AB if it is not present in the before state. Otherwise, the track remains unchanged. The relationship of the inspection pair AB is disconnected before the press when AB is absent, triggering the addition of AB. The rule must exclude cross-feedback counterexamples where other tracks (e.g., CD) are added, as these contradict the in_bucket consistent cases. The correct condition is: if AB is not present, add AB; if AB is present, do not alter it. The relationship before the press for AB is 'disconnected' when AB is absent, ensuring the addition of AB. The rule strictly applies to AB, not other tracks, aligning with in_bucket examples and excluding cross-feedback exceptions.

## R06-002

When the action K2 (pair CD) is pressed, it adds the track BC if and only if the track CD exists before the press. The presence of CD is the critical condition for the edit to apply. If CD is absent, BC is not added. This rule is validated by in_bucket examples where CD is present (BC is added) and contradicted in cross_feedback when CD is absent (BC is not added), confirming the necessity of CD's presence for the edit to trigger.

## R06-003

When B and E are not directly connected (indirect or disconnected) and BE is not present, action K3 adds BE. If BE is present, it is removed. The edit toggles BE's presence based on B/E's direct connection status. The condition is whether B and E are directly connected, with the action's effect dependent on this state. The exact update is to add BE if it is absent and B/E are disconnected, or remove BE if it is present and B/E are connected. This rule aligns with in_bucket examples and resolves cross_feedback contradictions by considering BE's presence and B/E's connection. The same button and relationship always select the same edit, ensuring consistency. The action's effect is determined by the pre-press relationship of the inspection pair, toggling BE based on B/E's connectivity. This approach accounts for both positive and counterexamples, maintaining task constraints.

## R06-004

When the inspection pair AB is disconnected (no direct track between A and B), the action K1 adds the track AB to the map. If AB is connected, K1 adds CD. If AB is indirect (no direct track but connected via others), K1 adds CD. If AB is direct (track exists), K1 removes CD. This rule resolves counterexamples where K1 added AB instead of CD when AB was disconnected, aligning with in_bucket examples where CD was added when AB was connected or indirect. The condition on before is AB's connectivity state, and the exact update depends on that state: add AB if disconnected, add CD if connected/indirect, remove CD if direct. Other cases remain unobserved.

## R06-005

When the action is K2 and the track DE is not present in the current state, add DE to the track list. Otherwise, leave the track list unchanged.

## R06-006

The action K2 removes the track AC from the map if and only if the inspection pair CD is disconnected (no direct track and no indirect path) and the track AC exists in the before state. This is strictly enforced: when CD is disconnected and AC is present, AC is removed; otherwise, the action does not occur, even if other tracks are modified. Counterexamples where CD is connected or AC is absent do not trigger the action, as the rule is conditionally applied only when both criteria are met.

## R06-007

When the action is K3 (inspection pair BE), the track AD is removed from the map. This rule applies universally for K3, as the same button and relationship always select the same edit. The next state is derived by removing AD from the before state, leaving all other tracks unchanged.

## R06-008

When the inspection pair AB is directly connected (i.e., the track AB exists in the current state), the action K1 removes the track AE. This is determined by checking if AB is directly connected before the action, and the edit targets AE specifically in this case.

## R06-009

When the action is K3 and the before state includes the pair BE, remove the track BE from the state. The rule applies only when BE is explicitly present in the before state; otherwise, no action is taken on BE. The condition is strictly dependent on the presence of BE in the before state for the edit to occur. Counterexamples in cross_feedback either violate the condition (BE absent) or involve untested scenarios where BE is added, which is not covered by the rule. The rule remains valid for cases where BE is present and K3 is pressed, as confirmed by in_bucket examples and the public task guide.
