# L1 Skill Library

## TK04-001

When action V1 is applied and the before state has A equal to B, the next state decreases A by 1, increases C by 1, and leaves B and D unchanged. This applies only when A and B are equal in the before state, as demonstrated by consistent examples where this condition holds and counterexamples where A≠B result in different updates.

## TK04-002

When action V3 is applied, the condition is that tank C is higher than tank D (HIGH). The rule applies by decreasing tank B by 1 and increasing tank D by 1, while tanks A and C remain unchanged. This is observed consistently across all provided transitions where C > D, with no examples for EQUAL or LOW cases, making the rule tentative for other comparison scenarios.

## TK04-003

When action is V2 and tank B is lower than tank C (LOW), opening the valve increases tank D by 1, leaving A, B, and C unchanged. This is observed in all examples where B < C, resulting in a level_delta of [0,0,0,1]. The condition is testable by comparing before[1] < before[2], and the next state is computed by adding 1 to D while keeping other tanks the same. Other cases (e.g., B ≥ C) are not covered here due to insufficient data.

## TK04-004

When action V3 is applied, if tanks C and D are EQUAL in the before state, then tank D increases by 1 while others remain unchanged. This is evidenced by all examples showing C=D before the action, resulting in a level_delta of [0,0,0,1]. The condition is testable by checking if before[2] == before[3], and the next_state is computed by adding [0,0,0,1] to the before state, clamped at zero. Counterexamples where C≠D do not invalidate this rule, as the condition explicitly requires equality for the delta to apply.

## TK04-005

When V1 is opened and the comparison between tanks A and B is LOW (A < B), the second tank (B) increases by 1 while the others remain unchanged. This applies only when A < B, as all observed transitions where this condition holds show B+1 with no changes to A, C, or D. Counterexamples where A ≥ B are outside the rule's scope, as the condition is unmet in those cases.

## TK04-006

When action V2 is applied, if the levels of tanks B and C are equal (B == C), then both B and C increase by 1, while A and D remain unchanged. This rule is supported by 9 consistent examples where B == C led to [0,1,1,0] deltas. Counterexamples where B ≠ C (e.g., B=8, C=12 with D increasing) do not invalidate the rule, as it only applies when B == C. The condition is testable by checking B == C in the 'before' state. Other cases (B ≠ C) are not covered, leaving their outcomes open. The next state is computed by adding 1 to B and C (clamped at 0 if negative) while leaving A and D unchanged.

## TK04-007

When V2 is opened, if the before state has B > C (HIGH), the next state is computed by adding 1 to A, subtracting 1 from B, adding 1 to C, and leaving D unchanged. This applies to all provided examples where B exceeds C, resulting in the level delta [1,-1,1,0]. The condition is strictly tied to B > C; when this is unmet, D may change unpredictably as no rule governs those cases. Counterexamples confirm that D remains unchanged only when B > C, validating the rule's scope.

## TK04-008

When action V1 is applied and the before state has A > B (HIGH comparison case), the next state is computed by adding 1 to A, leaving B unchanged, subtracting 1 from C, and adding 1 to D, with any negative values clamped to zero. This rule applies consistently across all observed transitions where A exceeds B, producing the level delta [1,0,-1,1]. Counterexamples arise when A ≤ B, as the rule is explicitly conditioned on A > B. The rule does not address EQUAL or LOW cases, leaving their behavior unobserved and open to further definition.

## TK04-009

When action V3 is applied, if tank C is less than tank D (LOW), the next state is computed by adding [1,0,1,-1] to the before state, clamping values to zero if necessary. This rule applies to all provided examples where C < D, resulting in the observed level deltas. Counterexamples arise when the condition C < D is unmet but the delta [1,0,1,-1] is applied, or when the delta deviates from the rule's prediction. Uncertain cases occur when the condition C < D is false, and no alternative rule is provided for other comparison cases (EQUAL or HIGH).
