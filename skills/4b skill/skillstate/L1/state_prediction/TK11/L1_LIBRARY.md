# L1 Skill Library

## TK11-001

When V1 is opened, if tanks A and B are equal (HIGH, EQUAL, or LOW comparison is EQUAL), the next state is calculated by subtracting 1 from A, adding 1 to B, and leaving C and D unchanged. This rule applies specifically to the EQUAL comparison case between A and B, as observed in all provided examples.

## TK11-002

When the action is V3 and tanks C and D are in a HIGH comparison (C > D), the next state is calculated by subtracting 1 from tank B and tank C, while tanks A and D remain unchanged. The resulting levels are clamped to zero if negative.

## TK11-003

When V2 is opened and tank B is lower than tank C (B < C), the level delta is [0, -1, 0, 1], meaning B decreases by 1, D increases by 1, while A and C remain unchanged. This rule applies consistently across all observed transitions where B < C.

## TK11-004

When V3 is opened and tanks C and D are equal, tank B decreases by 1, tank C increases by 1, and tank D decreases by 1, with all levels clamped to zero if necessary.

## TK11-005

When V2 is opened and tank B is higher than tank C (B > C), tank D decreases by 1 while tanks A, B, and C remain unchanged. This rule applies specifically to the comparison case where B exceeds C, with the delta vector [0, 0, 0, -1] applied to all four tanks.

## TK11-006

When the action is V2 and the before state has B > C (HIGH), the delta for all tanks is [0,0,0,0], leaving levels unchanged.

## TK11-007

When V2 is opened and tank B's level is less than tank C's level, tank D increases by 1 while all other tanks remain unchanged. This is determined by the comparison_case (LOW) between B and C in the before state, resulting in a delta of [0,0,0,1] for the next_state.

## TK11-008

When V1 is activated and tank A's level is higher than tank B's level, tank B's level increases by 1, while all other tanks remain unchanged.

## TK11-009

When V3 is opened and tank C is less than tank D (LOW comparison), tank B increases by 1 while all other tanks remain unchanged. The next state is calculated by adding [0,1,0,0] to the before state, clamped to zero.

## TK11-010

When V1 is opened and tank A is lower than tank B (A < B), the next state is computed by adding [1, -1, 0, 1] to the before state, clamping to zero if negative.

## TK11-011

When V2 is opened and the level of tank B equals the level of tank C, the next state is calculated by adding [1, -1, 0, 1] to each of the four tanks, ensuring no tank level goes below zero.
