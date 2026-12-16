# L1 Skill Library

## TK02-001

When the action is V3 and the comparison between tanks C and D is EQUAL (i.e., C == D), the next state is computed by decreasing A and B by 1, increasing C by 1, and leaving D unchanged.

## TK02-002

When the action is V3 and the comparison between C and D is LOW (C < D), the next state is [A-1, B, C-1, D]. This rule is consistent with all positive examples but contradicted in cross_feedback cases where the comparison was not LOW. Other comparison cases remain unobserved and unspecified.

## TK02-003

When the action is V1 and the level of tank A is higher than tank B (A > B), the next state is calculated by subtracting 1 from A, leaving B unchanged, subtracting 1 from C, and adding 1 to D. All values are clamped to zero if negative.

## TK02-004

When the action is V2 and tank B's level is higher than tank C's level (B > C), the next state is [A-1, B, C, D]. This rule applies specifically when B > C, as all observed transitions with V2 action show a -1 change in A while B, C, and D remain unchanged.

## TK02-005

When the action is V3 and the comparison between tanks C and D is LOW (C < D), the next state is calculated by decreasing tank A by 1 and leaving other tanks unchanged. This is because the valve V3's effect, triggered by the LOW comparison case, applies a delta of [-1, 0, 0, 0] to all four tanks, with tank A being the only one affected by this change vector.

## TK02-006

When the action is V2 and the level of tank B is less than the level of tank C, the next state is calculated by decreasing tank A by 1, increasing tank B by 1, leaving tank C unchanged, and increasing tank D by 1. All values are clamped to zero if they become negative.

## TK02-007

When the action is V3 and the level of tank C is less than tank D, the next state is calculated by decreasing tank C by 1 and leaving all other tanks unchanged. If the condition (C < D) is not met, the rule does not apply, and other changes may occur, but these are not specified by the current skill.

## TK02-008

When the action is V2 and the level of tank B exceeds tank C (B > C), the next state is calculated by applying a delta of [-1, 0, 0, 0], clamping values to zero. This ensures tank A decreases by 1 (or remains at 0 if already zero), while tanks B, C, and D remain unchanged. The rule applies only when B > C, and other cases remain unobserved.

## TK02-009

When the action is V2 and the levels of tanks B and C are equal, the next state is computed by adding 0 to tank A, 0 to tank B, 1 to tank C, and -1 to tank D, ensuring no level drops below zero.

## TK02-010

When the action is V3 and the level of tank C is higher than tank D, the next state increases tank C by 1, leaving other tanks unchanged.

## TK02-011

When the action is V2 and the comparison case between B and C is LOW (B < C), the next state is calculated by adding -1 to A, 1 to B, 0 to C, and 1 to D. If A would be negative, it is set to 0. This rule is consistent with the in_bucket examples and aligns with observed changes in cross_feedback where B < C, despite discrepancies in some cases due to clamping A to zero.

## TK02-012

When the action is V1 and the comparison between tanks A and B is EQUAL, the next state is [A+1, B, C, D-1]. This rule applies only when A and B are equal, with the delta vector [1,0,0,-1] applied to all four tanks simultaneously, ensuring no tank falls below zero. Other comparison cases (HIGH or LOW) are not covered by this rule and may involve different delta vectors not specified here.

## TK02-013

When the action is V1 and the comparison between tanks A and B is LOW (A < B), the next state increases A by 1 while leaving B, C, and D unchanged. This rule applies consistently to all observed cases meeting the condition. Counterexamples arise when A is not less than B, as the rule's condition is unmet, making the outcome undefined. Other scenarios remain unobserved and unspecified.
