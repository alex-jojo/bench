# L1 Skill Library

## TK08-001

When V2 is opened and tanks B and C are equal, the action decreases tank A and B by 1 each, while tanks C and D remain unchanged. This is determined by observing that all provided before states have B equal to C, and the consistent level_delta of [-1,-1,0,0] across transitions confirms the rule applies specifically when B equals C. Counterexamples where B≠C show inconsistent changes, validating the condition's necessity.

## TK08-002

When action is V3 and the comparison between tanks C and D is LOW (C < D), the next state is computed by decreasing A by 1, leaving B unchanged, decreasing C by 1, and increasing D by 1, with any negative values clamped to zero.

## TK08-003

When the action is V3 and the comparison between C and D is HIGH (C > D), the next state is calculated by subtracting 1 from A and D, leaving B and C unchanged. This applies to all examples where C > D, resulting in a level delta of [-1, 0, 0, -1], with no changes to B and C, and ensuring all levels remain non-negative.

## TK08-004

When action V3 is applied, if tank C is less than tank D (LOW), subtract 1 from tank A, leave tank B and C unchanged, and add 1 to tank D. This condition is consistent across all examples, where C=0 and D>0, resulting in the observed level_delta [-1,0,0,1].

## TK08-005

When action is V2 and B > C (before), apply delta [-1,1,-1,0] to [A,B,C,D], clamping to zero. This matches all examples where B exceeds C, causing A to decrease, B to increase, C to decrease, and D to remain unchanged.

## TK08-006

When action V2 is applied and tank B's level is higher than tank C's (B > C), the next state is computed by decreasing tank A by 1, increasing tank B by 1, and leaving tanks C and D unchanged. This rule consistently applies to the positive examples where B > C, as evidenced by the unchanged values of C and D. However, counterexamples show that when B > C, tank C sometimes decreases, contradicting the rule's requirement for C to remain unchanged. These inconsistencies suggest the rule may not fully capture the actual behavior, but the positive examples align with the stated condition and update. The discrepancy between the rule and counterexamples indicates an unobserved condition or variation in behavior that remains uncertain.

## TK08-007

When V2 is opened, if tank B is less than tank C (LOW), tank B decreases by 1 while other tanks remain unchanged. This is supported by 11 consistent cases where B < C and B decreased by 1. Counterexamples involve B ≥ C (EQUAL or HIGH), where the rule does not apply, and changes (e.g., B decreasing or other tanks changing) are not governed by the stated condition. The rule remains valid for B < C, but cases where B ≥ C are unobserved and uncertain.

## TK08-008

When action V1 is applied, if the level of tank A is less than tank B (LOW), then tank B decreases by 1 and tank D increases by 1, while tanks A and C remain unchanged. The resulting levels are clamped to nonnegative values.

## TK08-009

When V3 is opened and tank C is less than tank D (LOW), tank C decreases by 1, tank D increases by 1, and tank A decreases by 1, while tank B remains unchanged. This rule aligns with the positive example [0,9,3,10]→[0,9,2,11] and explains counterexamples where A changes, such as [4,3,3,6]→[3,3,2,7]. The original claim that A remains unchanged is contradicted by consistent evidence showing A decreases by 1 in all observed cases under this condition.

## TK08-010

When V3 is opened, if the level of tank C (third element) is higher than tank D (fourth element), then tank D's level decreases by 1 while others remain unchanged. This applies when the comparison between C and D is HIGH, resulting in a delta of [0,0,0,-1]. The condition is C > D in the before state, and the next state is computed by subtracting 1 from D (clamped at 0) while leaving A, B, and C unchanged.

## TK08-011

When action V2 is performed, if tank B (left side of V2 comparison) is HIGH relative to tank C, then tank B increases by 1, tank C decreases by 1, and tanks A and D remain unchanged. This is evidenced by the before state [0,8,2,12] where B=8 > C=2, leading to [0,9,1,12] with delta [0,1,-1,0]. Counterexamples show that when B is HIGH, A and D must not change, yet multiple test cases violate this, indicating inconsistencies in observed outcomes. The condition is testable by comparing B and C in the before state, and the rule applies specifically to this comparison case. Unobserved cases where B is EQUAL or LOW to C remain open as the skill does not specify their behavior.

## TK08-012

When action is V1 and tank A's level is higher than tank B's level (A > B), opening V1 increases B's level by 1 while leaving A, C, and D unchanged. This is evidenced by all observed transitions where A > B resulted in B increasing by exactly 1, with no changes to other tanks. Counterexamples where A ≤ B show inconsistent outcomes (e.g., D increasing or B decreasing), confirming the rule applies only when A > B. Unobserved cases (e.g., A < B) remain open as the rule does not specify their behavior.

## TK08-013

When action V1 is applied and tanks A and B are equal, the next state is computed by increasing A by 1, decreasing B and C by 1, and leaving D unchanged. This rule applies because all observed transitions with V1 where A=B show the consistent delta [1,-1,-1,0]. Counterexamples involve unequal A/B, where the rule does not apply, and next_state changes differ from this pattern. The condition on before is A=B, with the exact update [1,-1,-1,0]. Other cases remain unobserved or uncertain.

## TK08-014

When V3 is opened and tanks C and D are equal, tank A increases by 1 while others remain unchanged. This applies only when C=D in the before state, triggering the [1,0,0,0] change vector. The condition is testable by verifying C=D before opening V3. Counterexamples where C≠D (e.g., [1,8,0,7]→[0,8,0,8] or [0,1,3,1]→[0,1,3,0]) show the rule does not apply, as changes to D or A occur without meeting the C=D condition. The rule is consistent with in_bucket cases where C=D and next_state matches A+1, but no claims are made for scenarios where C≠D.
