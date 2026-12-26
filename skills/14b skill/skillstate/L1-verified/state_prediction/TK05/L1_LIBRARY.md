# L1 Skill Library

## TK05-001

When V1 is opened and the levels of tanks A and B are EQUAL, the first tank (A) decreases by 1 while the others remain unchanged. This applies to all observed cases where A and B are equal, producing the consistent level delta [-1, 0, 0, 0].

## TK05-002

When action V2 is applied, if the levels of tanks B and C are equal (comparison_case EQUAL), the next state is computed by decreasing A by 1, leaving B unchanged, increasing C by 1, and decreasing D by 1. This applies to all observed examples where B and C are equal, with the delta [-1, 0, +1, -1] applied simultaneously and any negative levels clamped to zero. Counterexamples where this delta was applied without B=C are invalid as they violate the condition. The rule holds consistently for the positive examples, while other cases remain unobserved or uncertain due to lack of specified rules.

## TK05-003

When action V1 is applied, if tank A's level is less than tank B's level (LOW), then tank A decreases by 1, tank C increases by 1, and tanks B and D remain unchanged. This rule applies to all observed transitions where the before state satisfies A < B, resulting in the level delta [-1, 0, 1, 0].

## TK05-004

When action V1 is applied and the before state has A > B (HIGH), the next state is computed by decreasing A by 1, increasing B by 1, leaving C unchanged, and increasing D by 1. This rule applies consistently across 13 observed examples where A > B, resulting in the level_delta [-1,1,0,1]. Counterexamples in cross_feedback involve cases where A = B (EQUAL) or A < B (LOW), which do not meet the rule's condition. These cases are untestable against the skill's claims, as the rule explicitly applies only to HIGH comparisons. The rule remains valid for the 13 consistent cases with no contradictions observed.

## TK05-005

When action is V3 and tanks C > D (HIGH), the next state decreases B and D by 1 each, with A and C unchanged ([0,-1,0,-1] delta). This applies only to cases where C > D, as shown by 15 consistent transitions. Counterexamples involve C ≤ D, where the rule does not apply. The condition is validated by the observed changes in positive examples and the absence of contradictions in cases where C > D. Other scenarios remain unobserved.

## TK05-006

When V3 is opened and C is higher than D (HIGH), tank B decreases by 1. This is supported by two transitions where B decreased by 1 (when D was 0, preventing further decrease). Counterexamples show D increased, contradicting the original claim that D also decreases, but the rule only specifies B's change. Cases where D increases or comparison cases are not HIGH (e.g., LOW, EQUAL) remain unobserved or uncertain under this condition.

## TK05-007

When action V3 is applied, if tank C (third element) is LOW compared to tank D (fourth element) in the before state, the next state is computed by decreasing tank B (second element) by 1, increasing tank C by 1, increasing tank D by 1, and leaving tank A (first element) unchanged. This applies only when C < D, resulting in level deltas [0,-1,1,1]. All changes occur simultaneously, and any negative levels are clamped to zero. The rule is validated by positive examples where C < D, and counterexamples where C ≥ D show inconsistent deltas, confirming the condition's necessity.

## TK05-008

When action is V3 and tanks C and D are EQUAL in the before state, opening V3 increases tank D by 1 while leaving other tanks unchanged. This is evidenced by all transitions where C and D were equal before the action, resulting in a +1 delta for D and 0 for others.

## TK05-009

When V2 is opened, if tank B's level is greater than or equal to tank C's level (B >= C), then tank C increases by 1 while other tanks remain unchanged. This is supported by 7 consistent transitions where B >= C led to [0,0,1,0] changes. Counterexamples show violations when B >= C but other tanks changed (e.g., A or D decreased), which contradicts the rule. However, cases where B < C and C still increased (e.g., [5,3,4,5] → [6,3,5,5]) indicate the rule does not apply when B < C, leaving those scenarios unobserved. The rule holds for B >= C but fails in counterexamples where other tanks changed despite B >= C, suggesting data inconsistencies or unaccounted factors.

## TK05-010

When V2 is opened and tank B is LOW compared to tank C, the next state increases tanks A and C by 1 while leaving B and D unchanged. This rule applies to all observed transitions where B < C, as the valve action consistently results in [A+1, B, C+1, D].
