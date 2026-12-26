# L1 Skill Library

## R05-001

When the inspection pair AB is disconnected, pressing K1 adds the track AB. The next state is the current state with AB added, as all observed transitions involve adding AB when A and B are not directly or indirectly connected. Other cases, such as when AB is already present or connected, are not covered by this rule and remain open.

## R05-002

The rule for action K2 is to add track BC if it is not already present in the before state. Positive examples (in_bucket) consistently show BC added when absent, while counterexamples (cross_feedback) include cases where BC was already present (no change) or other tracks were removed, which the rule does not address. The edit targets BC, adding it only when absent, as evidenced by all in_bucket transitions where BC was absent before and added afterward, with no contradictions in those cases. Other changes (e.g., track removals) are not part of the rule and may depend on different conditions.

## R05-003

When the inspection pair (BE) is in an indirect relationship (i.e., B and E are connected through other stations but not directly), pressing K3 adds the track BE. This rule applies to all observed transitions where the before state has B and E connected indirectly, and the action results in adding BE to the map. The counterexample shows that when BE is disconnected (no route between B and E), the rule does not apply, and the action may affect other tracks instead. The condition is strictly based on the pre-action relationship of the inspection pair, ensuring BE is added only when indirectly connected.

## R05-004

When the inspection pair BE is disconnected (no route exists between B and E), pressing K3 adds the track CE. This rule applies only when the before state lacks any connection between B and E. Counterexamples arise when BE is connected via existing tracks (e.g., CE or BE itself) in the before state, yet K3 adds BE instead of leaving CE unchanged, violating the rule that K3 should only edit CE when BE is disconnected. The condition separating valid cases from counterexamples is whether BE is disconnected in the before state; if so, K3 adds CE, otherwise, it should not modify CE.

## R05-005

When the inspection pair for action K1 (AB) is direct (i.e., AB is present in the before state), pressing K1 adds the track DE. This is evident from all transitions where AB exists in the before state, leading to DE being added in next_state, while all other tracks remain unchanged.

## R05-006

When the inspection pair AB is indirectly connected (i.e., stations A and B are connected through other stations but not directly), pressing K1 removes the track AC. This rule applies to all observed cases where the before state contains AC and the relationship between A and B is indirect, resulting in the removal of AC from the track map.

## R05-007

For action K2, if the inspection pair CD is disconnected (no route connects C and D), the button press removes the track AE. This rule applies when the before state has CD as disconnected, targeting AE for removal regardless of other tracks, with all other tracks remaining unchanged.

## R05-008

When action K3 is pressed, if the inspection pair BE is directly connected (i.e., the track BE exists in the before state), the track BD is removed. This is inferred from all observed transitions where K3 caused BD's removal, with BE always present in the before state, indicating a direct relationship for the inspection pair. Other cases (e.g., BE being indirect or disconnected) are not covered here due to lack of data.

## R05-009

When action K2 is pressed, if the track CD is present in the before state, it is removed; otherwise, no change occurs. This rule holds for cases where CD is present, as evidenced by consistent removal of CD and unchanged other tracks. However, counterexamples show unintended modifications (e.g., adding BC or removing AE) when CD is absent, violating the 'no change' condition. The rule remains valid for CD-present cases, but unobserved cases with CD absent may involve other unaccounted changes. The separation condition is the presence of CD in the before state: removal occurs if present, while absence allows for unspecified modifications not covered by the rule.
