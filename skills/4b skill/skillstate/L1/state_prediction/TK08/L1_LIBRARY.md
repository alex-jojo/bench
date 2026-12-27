# L1 Skill Library

## TK08-001

When B equals C, opening V2 decreases A and B by 1, leaving C and D unchanged. The next state is calculated by adding [-1, -1, 0, 0] to the before state, with all values clamped to zero if negative.

## TK08-002

When V3 is opened and tank C is less than tank D (C < D), the next state is computed by subtracting 1 from tank A, leaving tank B unchanged, subtracting 1 from tank C, and adding 1 to tank D. This rule applies based on the comparison case between C and D, resulting in the delta vector [-1, 0, -1, 1] for all four tanks.

## TK08-003

When V3 is opened and tank C is higher than tank D, apply a delta of [-1, 0, 0, -1] to all tanks, clamping to zero if negative.

## TK08-004

When V3 is opened and tank C is less than tank D, subtract 1 from tank A, leave B and C unchanged, and add 1 to tank D.

## TK08-005

When V2 is opened and tank B is higher than tank C (HIGH), the level deltas are [-1, +1, -1, 0], meaning tank A decreases by 1, tank B increases by 1, tank C decreases by 1, and tank D remains unchanged.

## TK08-006

When V2 is opened and B > C (HIGH), the next state is computed by subtracting 1 from A, adding 1 to B, and leaving C and D unchanged. This applies universally across all before states where B exceeds C.

## TK08-007

When V2 is opened and tank B is less than tank C (B < C), tank B decreases by 1, while tanks A, C, and D remain unchanged.

## TK08-008

When V1 is opened and tank A is less than tank B (A < B), the next state is calculated by adding [0, -1, 0, 1] to each tank, with any negative values clamped to zero.

## TK08-009

When valve V3 is opened and the level of tank C is less than the level of tank D (comparison_case = LOW), the next state is computed by subtracting 1 from tank C and adding 1 to tank D. This rule applies specifically to the condition where C < D, based on the observed effect in the provided example.

## TK08-010

When V3 is activated and tank C's level is higher than tank D's level (C > D), the valve reduces D's level by 1 while leaving all other tanks unchanged. The delta is [0, 0, 0, -1], applied simultaneously to all tanks.

## TK08-011

When V2 is activated and tank B's level is higher than tank C's level (B > C), the next state is computed by incrementing B by 1 and decrementing C by 1, while A and D remain unchanged. This rule applies specifically to the comparison case where B > C, with delta [0,1,-1,0].

## TK08-012

When V1 is opened and tank A is higher than tank B (A > B), tank B increases by 1, while tanks A, C, and D remain unchanged. This rule is derived from all observed transitions where V1 caused a +1 delta to B, with A > B in every case, and no variation in other tanks.

## TK08-013

When tanks A and B are equal, opening V1 increases A by 1, decreases B by 1, decreases C by 1, and leaves D unchanged. All tank levels are clamped to zero if negative.

## TK08-014

When V3 is opened and the comparison between tanks C and D is EQUAL (i.e., C equals D), the next state is calculated by adding [1, 0, 0, 0] to the before state, increasing tank A by 1 while leaving B, C, and D unchanged. This rule applies specifically to the EQUAL comparison case for V3, as evidenced by all transitions where C and D are equal prior to the action.
