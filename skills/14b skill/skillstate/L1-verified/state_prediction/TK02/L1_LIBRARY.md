# L1 Skill Library

## TK02-001

When action V3 is applied and the before state has tanks C and D equal, the next state is computed by subtracting 1 from tanks A and B, adding 1 to tank C, and leaving tank D unchanged. This is derived from the observed effect where all examples had C equal to D before the action, resulting in the consistent level delta of [-1,-1,1,0]. Other cases where C and D are not equal are not addressed here due to insufficient data.

## TK02-002

When action V3 is applied, the condition is that tank C's level is less than tank D's level (C < D). Under this condition, the next state is computed by subtracting 1 from tank A and tank C, while leaving tanks B and D unchanged. This applies to all observed transitions where the before state satisfies C < D, resulting in the level_delta [-1, 0, -1, 0]. The rule is consistent with 19 positive examples and contradicted by 5 counterexamples where C ≥ D, which violate the condition. Uncertain cases where C ≥ D are left unobserved as no rule is specified for them.

## TK02-003

When action is V1 and before state has A > B (HIGH), apply delta [-1, 0, -1, 1] to all tanks, clamping negative values to zero. This matches transitions where A exceeds B, causing A to decrease by 1, B unchanged, C decreases by 1, and D increases by 1. Counterexamples arise when A and B are equal or A < B, as the rule only applies for A > B (HIGH). Unobserved cases (e.g., EQUAL or LOW) remain undefined by this rule.

## TK02-004

When V2 is opened and B > C (HIGH), tank A decreases by 1, while B, C, and D remain unchanged. This applies when the before state has B > C, leading to the level_delta [-1,0,0,0]. All observed examples confirm this condition, though other cases are not covered here.

## TK02-005

When V3 is opened and the comparison between C and D is LOW (C < D), tank A decreases by 1 while B, C, and D remain unchanged. This rule is tentative, derived from a single example where [3,3,0,7] became [2,3,0,7], suggesting a specific delta [-1,0,0,0] for V3 in this comparison case.

## TK02-006

When V2 is opened and tank B is less than tank C (LOW), the next state is computed by subtracting 1 from A, adding 1 to B, leaving C unchanged, and adding 1 to D. This applies to all observed cases where B < C, with the delta [-1,1,0,1] applied simultaneously, ensuring no negative levels. The condition is testable by checking if before[1] < before[2], and the update is deterministic for this case. Counterexamples show the rule fails when B ≥ C, but the skill's condition remains valid for B < C cases.

## TK02-007

When action V3 is applied and tank C is less than tank D (LOW), subtract 1 from tank C while keeping other tanks unchanged. This rule applies to the observed case where [0,3,1,5] becomes [0,3,0,5] with level_delta [0,0,-1,0], indicating C decreases by 1 when C < D. The condition is testable by comparing C and D in the before state, and the effect is a deterministic change of -1 to C only.

## TK02-008

When action V2 is applied, if the comparison between tanks B and C is HIGH (B > C), then no changes occur in any of the four tanks, resulting in a level delta of [0,0,0,0]. This rule is tentative based on the single example provided, where the before state [0,3,1,5] (B=3, C=1) met the condition B > C and produced no change in the next state.

## TK02-009

When action V2 is applied, if the levels of tanks B and C are equal (B == C), the next state is computed by adding [0, 0, 1, -1] to the before state, clamping any negative values to zero. This rule applies consistently across the provided examples where B and C were equal, resulting in C increasing by 1 and D decreasing by 1, while A and B remain unchanged. The condition B == C separates the positive examples (where the rule holds) from counterexamples (where B != C and the rule does not apply). Other cases, such as B ≠ C, are not covered by this rule and remain open for further specification.

## TK02-010

When V3 is opened and tank C is higher than D (HIGH), tank C increases by 1 while others remain unchanged. This condition is strictly met in 13 consistent cases where C > D before action, with only C changing. Counterexamples involve C=D or C<D (violating HIGH) or unintended A/B changes, but these do not contradict the rule as it applies only to HIGH cases. Other scenarios (EQUAL/LOW) are not governed by this rule and remain open. The update preserves unaffected values and adheres to the HIGH condition for V3.

## TK02-011

When action V2 is applied, if tank B is LOW compared to tank C (B < C), the next state is computed by adding [0,1,0,1] to the before state, clamping negative values to zero. This rule applies to the observed transitions where B < C, resulting in B and D increasing by 1 while A and C remain unchanged.

## TK02-012

When V1 is opened and tanks A and B are equal, the next state increases A by 1, decreases D by 1, and leaves B and C unchanged, with D clamped at zero if necessary.

## TK02-013

When action is V1 and tank A is less than tank B (LOW comparison case), opening V1 increases tank A by 1 while leaving tanks B, C, and D unchanged. This is confirmed by 14 consistent transitions where A < B in the before state, resulting in a level_delta of [1,0,0,0]. Counterexamples either violate the A < B condition (e.g., A ≥ B) or show unintended changes (e.g., D decreases), which fall outside the rule's scope or suggest unobserved factors. The rule applies only when A < B, and other cases remain unobserved or uncertain.
