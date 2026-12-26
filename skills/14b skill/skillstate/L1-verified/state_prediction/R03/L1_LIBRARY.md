# L1 Skill Library

## R03-001

When the inspection pair AB is disconnected (no direct track between A and B), pressing K1 adds the track AC. This rule applies when the before state has no direct connection between A and B, and the edit is to add AC regardless of other tracks, with all other tracks remaining unchanged.

## R03-002

When the inspection pair for action K2 (CD) is direct (i.e., the track CD is present in the before state), pressing K2 adds the track AE. This rule applies because all observed transitions with K2 as the action and CD present in the before state result in AE being added, while other tracks remain unchanged.

## R03-003

When the action is K2, if the inspection pair CD is disconnected (no route between C and D), pressing K2 adds the track CD. However, counterexamples show this rule is inconsistently applied, as K2 sometimes fails to add CD when disconnected or removes unrelated tracks instead, indicating the rule's reliability is uncertain. Positive examples align with the rule, but counterexamples reveal exceptions where the action deviates, suggesting the condition may not fully capture the behavior in all cases.

## R03-004

When the inspection pair BE is disconnected, pressing K3 adds the track DE. This is determined by checking if B and E are disconnected in the before state, and if so, adding DE to the state. The rule applies regardless of other tracks, as long as DE is not already present, and the inspection pair's relationship is disconnected.

## R03-005

When the action is K1 and the inspection pair AB is direct (i.e., track AB is present in the before state), remove the track AD. This rule is derived from the observation that in all provided transitions where K1 is pressed and the before state includes AB, the track AD is removed, while other tracks remain unchanged. The condition (AB being direct) is testable on the before state, and the edit (removing AD) is applied exactly once. Other cases where AB is indirect or disconnected are not covered here, as the data does not include such scenarios.

## R03-006

When the inspection pair BE is indirectly connected (i.e., B and E are not directly linked but share a path through other stations), pressing K3 removes the track BC. This rule applies consistently across all observed transitions where BC was present and BE was indirectly connected, as the action targets BC specifically in such cases.

## R03-007

When the inspection pair CD is disconnected (no direct or indirect route between C and D), pressing K2 removes the track BD. This is inferred from all observed transitions where BD was present and its removal occurred only when CD had no connection, regardless of other tracks. The condition checks if C and D are disconnected in the before state, and if true, BD is removed; otherwise, the action has no effect on BD.

## R03-008

When the action is K1 and the inspection pair AB is in an indirect relationship (i.e., no direct track between A and B but connected via other stations), pressing K1 removes the track BE. This is evidenced by all observed transitions where BE is present in the before state and AB is indirectly connected, resulting in BE being removed upon pressing K1. The counterexample involves AB being directly connected, which does not meet the required condition for the rule to apply, thus leaving the outcome of BE's removal in such cases unobserved and open.

## R03-009

When action K3 is pressed, if the track BE exists in the current state, remove it; otherwise, do nothing. The condition is the presence of BE in the before state, and the operation is to remove BE from the state, leaving all other tracks unchanged.
