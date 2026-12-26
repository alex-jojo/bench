# L1 Skill Library

## TK07-001

When action V2 is applied, if the before state has B equal to C, then A decreases by 1 and D increases by 1, while B and C remain unchanged. This condition is consistently met across all observed examples, with the change vector [-1, 0, 0, 1] applied to the four-tank system.

## TK07-002

When action V2 is applied and the level of tank B is less than tank C (LOW), the next state is computed by decreasing tank A by 1, increasing tank B by 1, decreasing tank C by 1, and leaving tank D unchanged. This applies to all observed transitions where B < C, resulting in the level delta [-1,1,-1,0].

## TK07-003

When V1 is opened, if the level of tank A is less than tank B (A < B), then tank B's level decreases by 1, while tanks A, C, and D remain unchanged. This condition is consistently met across all provided examples, where the observed effect matches the rule: next_state[i] = max(0, before[i] + delta[i]) with delta = [0, -1, 0, 0] applied only when A < B.

## TK07-004

When action V3 is performed, if the level of tank C is LOW compared to tank D (C < D), then tank B's level decreases by 1, while tanks A, C, and D remain unchanged. This rule applies to all observed transitions where the before state satisfies C < D, resulting in a level_delta of [0,-1,0,0].

## TK07-005

When V1 is opened and the comparison between A and B is HIGH (A > B), the next state is computed by decreasing B by 1, increasing C by 1, and leaving A and D unchanged, with any negative values clamped to zero. This is supported by all observed transitions where A exceeds B, resulting in the level delta [0,-1,1,0].

## TK07-006

When action V2 is applied, if the level of tank B (before[1]) is greater than tank C (before[2]), then tank C decreases by 1 (clamped at 0), while tanks A, B, and D remain unchanged. This condition is supported by all examples where B > C, and the observed effect matches the rule [0,0,-1,0] level delta. Counterexamples arise when B ≤ C, as the rule does not specify behavior in these cases, leading to unobserved changes in A, B, or D. The skill remains valid for the specified condition but leaves other scenarios open.

## TK07-007

When action V1 is applied and the comparison between tanks A and B is HIGH (A > B), the next state is computed by adding [0, 0, 1, 0] to the before state, resulting in C increasing by 1 while A, B, and D remain unchanged. This rule applies when the left tank (A) of V1's assigned pair exceeds the right tank (B), and the change vector [0,0,1,0] is applied to all four tanks simultaneously, ensuring no negative levels.

## TK07-008

When V2 is opened and B < C (LOW), B increases by 1, C decreases by 1, and A and D remain unchanged. This rule applies to the observed case [0,3,4,6] → [0,4,3,6]. Counterexamples show A or D changing when B < C, violating the rule. The condition (B < C) is testable on the before state, but the observed changes in A/D during these cases contradict the rule. The skill remains valid for the positive example, while counterexamples suggest unexplained exceptions or errors in data consistency.

## TK07-009

When action is V3 and tanks C and D are equal, the next state is computed by adding 0 to A, 1 to B, 1 to C, and 0 to D. This applies to all observed examples where the before state has C and D equal, producing the level delta [0,1,1,0]. The condition is testable by checking if C equals D in the before state, and the update is unconditional for this case.

## TK07-010

When action V3 is applied, if tank C is higher than tank D (HIGH), the next state is computed by adding [1, -1, 1, 0] to the before state, clamping negative values to zero. This rule applies consistently across all observed transitions where C > D, resulting in A increasing by 1, B decreasing by 1, C increasing by 1, and D remaining unchanged.

## TK07-011

When action V3 is applied, if the level of tank C (third element) is greater than tank D (fourth element) in the before state, the next state increases tank A (first element) by 1, leaves tank B (second element) unchanged, increases tank C (third element) by 1, and leaves tank D (fourth element) unchanged. This rule applies to the observed examples where C > D, resulting in level deltas [1,0,1,0]. However, counterexamples show that even when C > D, tank B sometimes decreases, contradicting the rule. The rule remains valid for the positive examples but fails in cases where B changes despite C > D, indicating uncertainty about unobserved scenarios.

## TK07-012

When action V1 is performed, if the before state has A equal to B (comparison case EQUAL), the next state is computed by adding 1 to A and B, leaving C unchanged, and subtracting 1 from D, with any negative values clamped to zero. This rule applies to all observed transitions where A and B are equal, resulting in a level delta of [1,1,0,-1]. The condition is strictly A = B, and the update is deterministic for this case. Other scenarios (e.g., A ≠ B) are not governed by this rule and remain unobserved. The rule is consistent with 6 positive examples and does not contradict any records, as cross-feedback uncertainties arise only when the condition (A = B) is unmet, leaving those cases unresolved by the stated rule.
