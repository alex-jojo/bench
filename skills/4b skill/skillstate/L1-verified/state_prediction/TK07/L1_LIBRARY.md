# L1 Skill Library

## TK07-001

When B and C are equal, opening V2 decreases A by 1, leaves B and C unchanged, and increases D by 1. When B and C are not equal, V2 applies delta [-1, +1, -1, 0]. The rule is determined by the comparison between B and C: if B = C, apply [ -1, 0, 0, +1 ]; otherwise, apply [ -1, +1, -1, 0 ]. This separates in_bucket examples (equal B/C) from cross_feedback counterexamples (non-equal B/C), ensuring consistency with all observed evidence. All updates are applied simultaneously, with tank levels clamped to zero if negative.

## TK07-002

When B is less than C, opening V2 applies a delta of [-1, 1, -1, 0] to all tanks, clamping to zero if negative.

## TK07-003

When V1 is opened, if the level of tank A is less than the level of tank B (comparison case LOW), then tank B decreases by 1, while tanks A, C, and D remain unchanged. All levels are clamped to zero if negative.

## TK07-004

When the action is V3 and the comparison between tanks C and D is LOW (C < D), the next state is computed by subtracting 1 from tank B and leaving other tanks unchanged, with all values clamped to zero if negative.

## TK07-005

When V1 is activated and the level of tank A is higher than tank B (A > B), the resulting changes are [0, -1, +1, 0]. This rule applies consistently across all observed transitions where A > B, with no variation in the delta vector.

## TK07-006

When the action is V2 and the level of tank B is higher than tank C (B > C), the next state is computed by decreasing tank C by 1, while tanks A, B, and D remain unchanged. If the resulting level of C is below zero, it is set to zero.

## TK07-007

When V1 is opened and tanks A and B are in a HIGH comparison (A > B), the next state is calculated by adding [0, 0, 1, 0] to the before state, clamping all values to zero if negative.

## TK07-008

When V2 is activated and tank B's level is less than tank C's level (B < C), the next state is computed by adding 1 to tank B, subtracting 1 from tank C, and leaving tanks A and D unchanged. This rule applies specifically to the comparison case where B is lower than C, resulting in a delta of [0, 1, -1, 0].

## TK07-009

When action V3 is applied and tanks C and D are equal, the next state is calculated by adding [0, 1, 1, 0] to the before state, resulting in tank B increasing by 1, tank C increasing by 1, and tanks A and D remaining unchanged.

## TK07-010

When V3 is opened and tank C's level is higher than tank D's, the next state is calculated by adding [1, -1, 1, 0] to each tank's level, with negative values clamped to zero.

## TK07-011

When V3 is opened and tank C's level is higher than tank D's (C > D), both C and D increase by 1, while tanks A and B remain unchanged. This is determined by the comparison_case of C > D (HIGH), resulting in a delta of [1, 0, 1, 0] applied to all four tanks simultaneously.

## TK07-012

When V1 is opened and tanks A and B are equal, add 1 to both A and B, leave C unchanged, and subtract 1 from D. If any tank's level becomes negative, set it to zero.
