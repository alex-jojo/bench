# L1 Skill Library

## R11-001

When the inspection pair for K3 (BE) is directly connected (i.e., BE exists in the before state), pressing K3 adds the track AC. This rule applies because all observed transitions involve BE being present, and the action consistently adds AC, indicating that the presence of BE triggers the addition of AC regardless of other tracks.

## R11-002

When the inspection pair BE is disconnected (no direct or indirect route between B and E), pressing K3 adds the track AE. This rule applies to all before states where BE is disconnected, as evidenced by consistent AE additions in 13 transitions. The counterexample involves a state where BE was connected via B-D-C-E, violating the condition. Thus, the rule holds for cases where BE is disconnected, while connected states may trigger different edits. Other tracks remain unchanged unless explicitly modified by the action.

## R11-003

When the relationship between the inspection pair AB is indirect (i.e., A and B are connected via other stations but not directly), pressing K1 adds the track BE. This is determined by checking if A and B are not directly connected but have an indirect path in the before state; if true, BE is added to the track map, leaving all other tracks unchanged. Counterexamples involve direct AB connections, which do not trigger the rule, and uncertain cases lack sufficient data to confirm or refute the rule's application.

## R11-004

When the inspection pair CD is disconnected (no direct track between them), pressing K2 adds the track CD.

## R11-005

When action K2 is pressed, if the track DE is not present in the before state, add it. This is determined by observing that every transition involving K2 adds DE regardless of other tracks, indicating a rule to add DE when it's absent.

## R11-006

When action K1 is pressed, if the track AB exists in the current state, it is removed; otherwise, no change occurs. This is determined by observing that every transition where AB was present in the 'before' state resulted in its removal in 'next_state', while other tracks remained unchanged. The condition is the presence of AB in the 'before' state, and the operation is its removal.

## R11-007

When the action is K2 and the inspection pair CD is directly connected (i.e., the track CD exists in the before state), the edit is to remove the track AD if it is present. This rule applies because all observed transitions involve removing AD when CD is directly connected, indicating that the presence of CD triggers the removal of AD, regardless of other tracks, as long as AD exists in the before state. The counterexample in cross_feedback does not contradict this rule, as the condition (CD being directly connected) was not met in that case, and the observed change (adding DE) is unrelated to the rule's scope.

## R11-008

When the inspection pair AB is disconnected, pressing K1 removes the track CD if it exists in the current state. This is supported by consistent removal of CD in transitions where AB had no direct or indirect connection, while the counterexample involves AB being connected, violating the condition. The rule remains valid as the counterexample does not meet the required condition for the action to apply.

## R11-009

When the action is K3 and the inspection pair BE is indirectly connected (i.e., connected through other stations), the track CE is removed if present in the before state. This rule applies only when CE exists in the map and BE's indirect connection is confirmed by existing paths. The removal of CE breaks the indirect link between B and E by eliminating the track connecting E to the network via C. Counterexamples show that CE must be present and BE must be indirectly connected for the rule to trigger; otherwise, no change occurs. The condition separates successful cases (CE present, BE indirect) from failures (CE absent or BE disconnected).
