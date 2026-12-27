# L1 Skill Library

## TK11-001

When V1 is opened, if tanks A and B are equal (EQUAL comparison), the next state is calculated by subtracting 1 from A, adding 1 to B, and leaving C and D unchanged. The rule applies exclusively to EQUAL comparisons between A and B, as evidenced by in_bucket examples and validated against cross_feedback counterexamples.

## TK11-002

When the action is V3 and tanks C and D are in a HIGH comparison (C > D), the next state is calculated by subtracting 1 from tank B and tank C, while tanks A and D remain unchanged. The resulting levels are clamped to zero if negative.

## TK11-003

When V2 is opened and tank B is lower than tank C (B < C), the level delta is [0, -1, 0, 1], meaning B decreases by 1, D increases by 1, while A and C remain unchanged. This rule applies consistently across all observed transitions where B < C.

## TK11-004

When V3 is opened, the changes to tanks B, C, and D depend on the comparison between C and D. If C equals D, B decreases by 1, C increases by 1, and D decreases by 1. If C > D, B decreases by 1, C decreases by 1, and D remains unchanged. If C < D, B increases by 1, C remains unchanged, and D remains unchanged. All levels are clamped to zero if necessary. The rule applies regardless of whether C and D are equal, with changes varying based on their relative values.

## TK11-005

When V2 is opened and tank B is higher than tank C (B > C), tank D decreases by 1 while tanks A, B, and C remain unchanged. This rule applies specifically to the comparison case where B exceeds C, with the delta vector [0, 0, 0, -1] applied to all four tanks.

## TK11-006

When the action is V2 and the before state has B > C (HIGH), the delta for all tanks is [0, 0, 0, -1]. This rule aligns with the in_bucket example, where B=4 and C=3 (HIGH) result in D decreasing by 1 (clamped to 0). Cross_feedback counterexamples (e.g., [5,2,3,4] with B < C) correctly reject the rule’s applicability outside HIGH B>C states. The rule is consistent for HIGH cases but untested for other comparisons (LOW, EQUAL), leaving those scenarios open to further analysis.

## TK11-007

When V2 is opened and tank B's level is less than tank C's level (LOW), tank D increases by 1 while tanks A, B, and C remain unchanged. This is determined by the comparison_case (LOW) between B and C in the before state, resulting in a delta of [0,0,0,1] for the next_state. However, the rule is contradicted by multiple counterexamples where B changes, indicating the rule may not universally apply. The correct condition is that when V2 is opened and B < C, D increases by 1, but other tanks may change based on unobserved factors. The original rule is inconsistent with evidence, leaving the exact update uncertain for cases where B < C but B changes, as these scenarios cannot be fully validated by the given data. The rule is applied only when B < C, but the delta must be adjusted to match observed outcomes in some cases, though this remains unconfirmed.

## TK11-008

When V1 is activated and tank A's level is higher than tank B's level, tank B's level increases by 1, while all other tanks remain unchanged.

## TK11-009

When V3 is opened and tank C is less than tank D (LOW comparison), tank B increases by 1 while all other tanks remain unchanged. The next state is calculated by adding [0,1,0,0] to the before state, clamped to zero.

## TK11-010

When V1 is opened and tank A is lower than tank B (A < B), the next state is computed by adding [1, -1, 0, 1] to the before state, clamping to zero if negative.

## TK11-011

When V2 is opened and the level of tank B equals the level of tank C, the next state is calculated by adding [1, -1, 0, 1] to each of the four tanks, ensuring no tank level goes below zero.
