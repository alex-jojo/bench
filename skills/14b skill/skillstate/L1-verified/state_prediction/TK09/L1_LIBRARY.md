# L1 Skill Library

## TK09-001

When action V3 is applied and the before state has C equal to D (i.e., tanks C and D are at the same level), the next state is determined by subtracting 1 from tanks A and B, adding 1 to tank C, and leaving tank D unchanged. This rule applies unconditionally to all such cases, as observed in the transitions where C and D were equal before the action, resulting in the level delta [-1,-1,1,0].

## TK09-002

When action is V3 and the comparison between C and D is LOW (C < D), the next state is computed by subtracting 1 from A, leaving B and C unchanged, and adding 1 to D.

## TK09-003

When V2 is opened and B equals C, subtract 1 from A, add 1 to C, and leave B and D unchanged. This applies to cases where the before state has B and C equal, resulting in the level delta [-1,0,1,0]. The rule only triggers when B=C, and no claims are made about other scenarios. Counterexamples where B≠C are outside this rule's scope, as the condition is unmet and no alternative update is defined.

## TK09-004

When V1 is opened and the comparison between A and B is LOW (A < B), the next state is computed by decreasing B and C by 1, while A and D remain unchanged. This is observed consistently across all provided examples where A < B, with the effect [0,-1,-1,0]. The condition is testable by checking if A < B in the before state, and the rule applies only when this condition holds. Other cases (EQUAL or HIGH) are not covered by the provided data and remain open.

## TK09-005

When action is V1 and the comparison between A and B is HIGH (A > B), the next state is computed by applying the update vector [0, -1, +1, +1] (leaving A unchanged, decreasing B by 1, increasing C and D by 1, with levels clamped at zero). This rule is supported by 12 consistent examples in in_bucket where A > B and the update matches. Counterexamples in cross_feedback involve cases where A ≤ B (LOW or EQUAL), violating the HIGH condition, leading to inconsistent updates (e.g., C decreasing instead of increasing). Uncertain cases arise when A ≤ B, as no alternative rules are defined for EQUAL or LOW scenarios. The rule applies exclusively under the HIGH condition for V1, with other cases unverified.

## TK09-006

When action V1 is applied, if tanks A and B are EQUAL, tank C decreases by 1 while other tanks remain unchanged. This is supported by four consistent transitions where A=B before V1, resulting in [0,0,-1,0] deltas. Counterexamples with A≠B (e.g., [1,2,3,11]→[1,1,2,11]) are excluded as the condition requires A=B. No contradictions exist; all observed cases align with this rule when the EQUAL condition is met. Unobserved cases where A≠B are left open since the rule does not specify behavior for those scenarios.

## TK09-007

When the action is V2 and tank B's level is less than tank C's level (B < C), opening V2 increases tank D's level by 1 while leaving tanks A, B, and C unchanged. This rule applies to all observed transitions where the before state satisfies B < C, resulting in a level_delta of [0, 0, 0, 1]. Counterexamples involve cases where B ≥ C but D still increases, which fall outside the rule's scope as the condition B < C is unmet. The rule remains consistent with positive examples where B < C and D increases by 1, while counterexamples do not contradict it since they violate the rule's prerequisite condition.

## TK09-008

When action V3 is executed and the comparison between tanks C and D is HIGH (C > D), the third tank (C) increases by 1 while others remain unchanged. This is observed consistently across all provided examples where C exceeds D before the action, resulting in a level delta of [0, 0, 1, 0]. The condition is testable by checking if the third element (C) in the before state is greater than the fourth (D). Unobserved cases where C ≤ D remain open as the rule does not specify their behavior.

## TK09-009

When action V1 is taken and the comparison between A and B is HIGH (A > B), the next state is computed by adding [0,0,1,1] to the before state, clamping any negative values to zero. This rule is tentative due to limited examples and inconsistencies in counterexamples where B decreases instead of remaining unchanged despite meeting the HIGH condition. The condition on before is A > B, and the exact update is [0,0,1,1].

## TK09-010

When V2 is opened, if the level of tank B is higher than tank C (B > C), then tank B increases by 1, tank C decreases by 1, and tanks A and D remain unchanged. This is observed in all provided examples where the before state satisfies B > C, leading to the level delta [0,1,-1,1].

## TK09-011

When action V2 is applied, if before state has B > C (comparison case HIGH), then next_state is computed by adding [0,1,0,1] to [A,B,C,D], clamping negative values to zero. This matches the observed transitions where B and D increase by 1 while A and C remain unchanged.
