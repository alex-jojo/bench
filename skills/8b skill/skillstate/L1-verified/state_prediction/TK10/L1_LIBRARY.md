# L1 Skill Library

## TK10-001

When the action is V1 and the level of tank A is less than the level of tank B, the next state is calculated by decreasing tank B by 1 and increasing tank D by 1, while tanks A and C remain unchanged. All values are clamped to zero if they become negative.

## TK10-002

When the action is V2 and the before state has B equal to C, the next_state is [A, B-1, C, D+1].

## TK10-003

When the action is V3 and the level of tank C is less than tank D (C < D), the next state is calculated by decreasing tank D's level by 1, while all other tanks remain unchanged. This rule applies specifically to the observed effect where only D's level changes by -1, based on the consistent pattern in the provided transitions where C < D in all cases. Cases where C is not less than D are left unobserved and not governed by this rule.

## TK10-004

When the action is V2 and the level of tank B is less than or equal to the level of tank C, the next state increases tank D by 1 while leaving tanks A, B, and C unchanged. This applies when the comparison between B and C is LOW (B < C) or EQUAL (B = C), with the change vector [0,0,0,1] applied to all four tanks simultaneously.

## TK10-005

When the action is V3 and the comparison between C and D is HIGH (C > D), the next state is computed by increasing B by 1, decreasing C by 1, and leaving A and D unchanged. This applies consistently across all observed transitions where C > D, resulting in a level delta of [0,1,-1,0]. Other cases (C ≤ D) are not covered by this rule and remain unspecified.

## TK10-006

When the action is V1 and the levels of tanks A and B are equal, opening V1 increases tank B by 1 while leaving other tanks unchanged. This rule applies specifically when A equals B, with no other conditions or variations observed in the provided examples. If A ≠ B, the rule does not specify changes, leaving other outcomes unobserved. All other cases remain uncertain. The rule's effect is exclusive to A = B, and deviations in other scenarios are not governed by this skill. The update vector is [0, +1, 0, 0] when A = B, and undefined otherwise. The rule is consistent with 6 positive examples and does not contradict any observed cases where A = B. Counterexamples involve A ≠ B, which fall outside the rule's scope. The skill remains valid for its specified condition.

## TK10-007

When the action is V2 and the level of tank B is higher than tank C, the next state is calculated by increasing tank A by 1, decreasing tank B by 1, leaving tank C unchanged, and decreasing tank D by 1. If the condition is not met, the rule does not apply.

## TK10-008

When the action is V1 and the level of tank A is greater than tank B, the next state is computed by increasing tank A by 1, leaving tank B unchanged, decreasing tank C by 1, and increasing tank D by 1. If any resulting level is negative, it is set to zero. For other conditions, the update is unspecified.

## TK10-009

When the action is V1 and the before state has A > B, the next state is [A+1, B, C, D+1]. Otherwise, the effect is undefined.

## TK10-010

When the action is V3, if the level of tank C equals the level of tank D, the next state is calculated by increasing tanks A and B by 1, leaving tank C unchanged, and decreasing tank D by 1. If C does not equal D, only tank D is decreased by 1. This rule is validated by positive examples where C=D and the specified deltas are applied, while counterexamples where C≠D show D is always decreased by 1, indicating the rule applies universally for D's decrement but adds A/B increments only when C=D. The rule separates cases based on C=D condition for A/B changes, while D's decrement is consistent across all cases. The rule remains consistent with all evidence, as all counterexamples align with D being decreased by 1 when C≠D, and A/B increments only when C=D. The rule is fully supported by the provided examples and cross-feedback, with no contradictions. The skill is fully determined and no uncertainty remains. The rule is: apply [1,1,0,-1] if C=D, else [0,0,0,-1].
