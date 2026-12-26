# L1 Skill Library

## TK11-001

When action V1 is performed, if tanks A and B are equal, tank A decreases by 1, tank B increases by 1, and tanks C and D remain unchanged. This rule applies only to cases where A = B before V1 is opened, producing the delta [-1,1,0,0]. All observed transitions with A = B follow this pattern, while cases with A ≠ B are not governed by this rule and remain unobserved. No contradictions exist in the consistent examples, and uncertain cases involve scenarios outside the rule's scope.

## TK11-002

When the action is V3 and tank C > D, the effect is [0, -1, -1, 0]. This rule applies only when C > D, as seen in 20 consistent examples where B and C decreased by 1 while A and D remained unchanged. Counterexamples (1 case) involve C ≤ D, where the rule does not apply, and observed changes (e.g., B increasing) contradict the rule's effect. Uncertain cases (2) involve C = D, where the rule's condition is unmet but no definitive evidence confirms or denies alternative behavior. The rule remains valid for C > D scenarios, with no contradictions in the supported cases.

## TK11-003

When action is V2 and the comparison between B and C is LOW (B < C), the next state is computed by decreasing B by 1 and increasing D by 1, with A and C unchanged. This applies when the before state has B < C, ensuring the delta [0, -1, 0, 1] for the four tanks.

## TK11-004

When action is V3 and the levels of tanks C and D are equal (C == D), the next state is computed by decreasing B by 1, increasing C by 1, and decreasing D by 1, with A unchanged. This rule applies to all examples where C and D are equal before opening V3, resulting in the observed level deltas [0, -1, 1, -1]. The counterexamples in cross_feedback involve cases where C != D, violating the condition and producing different deltas. The rule is consistent with 6 positive examples and 3 counterexamples where the condition was unmet, confirming the condition C == D as the critical requirement for the update [0, -1, 1, -1].

## TK11-005

When V2 is opened, if tank B is higher than tank C (B > C), then tank D decreases by 1, while tanks A, B, and C remain unchanged. This is observed in all transitions where the before state has B > C, leading to a level delta of [0,0,0,-1]. The condition is testable by comparing the levels of tanks B and C in the before state.

## TK11-006

When V2 is opened and tank B's level is higher than tank C's (comparison_case HIGH), no changes occur to any tanks, resulting in the same state as before. This is because the valve's action under this condition applies a zero delta vector, leaving all levels unchanged.

## TK11-007

When action V2 is applied and tank B is LOW compared to tank C (B < C), tank D increases by 1. This rule is supported by the positive example [4,0,5,5] → [4,0,5,6], where B < C and D increases. Counterexamples show B decreases (e.g., [5,2,3,4] → [5,1,3,5]) and D increases despite B < C, contradicting the claim that B remains unchanged. The condition is testable by checking B < C, and the effect is D+1. Other changes (e.g., B decreasing) are unexplained by the rule and remain unaddressed due to limited data.

## TK11-008

When action V1 is applied and the comparison between tanks A and B is HIGH (A > B), tank B increases by 1 while other tanks remain unchanged. This is determined by observing that all provided examples have A > B before the action, resulting in a level delta of [0,1,0,0]. The condition is testable by comparing A and B in the 'before' state, and the update applies only when A exceeds B, with no changes otherwise. Other cases (EQUAL or LOW) are not covered in the examples and remain unverified.

## TK11-009

When action is V3 and the comparison between C and D is LOW (C < D), the second tank (B) increases by 1 while others remain unchanged. This is supported by 11 consistent examples where V3 opened under C < D resulted in B+1. The alleged counterexample ([4,1,6,5]→[4,0,5,5]) fails because C=6 > D=5 (HIGH), violating the LOW condition. Thus, the rule holds without contradiction.

## TK11-010

When action V1 is applied and the comparison between tanks A and B is LOW (A < B), the next state is computed by adding [1, -1, 0, 1] to the respective tanks, clamping values below zero to zero. This rule applies to all observed transitions where A < B, as the consistent level delta [1,-1,0,1] matches the effect across all examples. Counterexamples involve cases where A ≥ B, which fall outside the rule's condition. The rule does not specify behavior for EQUAL or HIGH comparisons, leaving those cases unobserved.

## TK11-011

When action V2 is applied and the before state has B equal to C, the next state is computed by adding [1, -1, 0, 1] to the respective tanks, clamping negative values to zero. This rule applies strictly to cases where B=C, resulting in A increasing by 1, B decreasing by 1, C unchanged, and D increasing by 1. Counterexamples where B≠C are invalid as the rule does not apply, and unobserved cases where B≠C remain open.
