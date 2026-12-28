# L1 Skill Library

## TK03-001

When V2 is opened and tank B is lower than tank C (B < C), the water levels are updated by subtracting 1 from A and B, adding 1 to C, and leaving D unchanged. This applies universally for all before states where B < C, with no exceptions observed in the provided examples.

## TK03-002

When B equals C, opening V2 decreases A and C by 1 while leaving B and D unchanged.

## TK03-003

When V3 is opened and tanks C and D are equal, subtract 1 from tanks A and C, leaving B and D unchanged. If any resulting tank level is below zero, set it to zero.

## TK03-004

When V2 is opened and tank B's level is less than tank C's level (B < C), the next state is computed by subtracting 1 from tank A, leaving B unchanged, adding 1 to tank C, and leaving D unchanged. This applies specifically to the comparison case where B < C, with the delta vector [-1, 0, 1, 0].

## TK03-005

When V3 is opened and tank C is lower than tank D (C < D), the next state is computed by decreasing tank A by 1, increasing tank B by 1, increasing tank C by 1, and leaving tank D unchanged. All values are clamped to zero if negative.

## TK03-006

When the action is V3, the next state is computed by decreasing the third tank (C) by 1, while all other tanks remain unchanged. This applies regardless of the comparison case between tanks C and D, as the delta is consistently [0, 0, -1, 0] across all observed transitions.

## TK03-007

When action V2 is opened and tank B's level is higher than tank C's level (B > C), tank D's level increases by 1, while tanks A, B, and C remain unchanged. This rule applies consistently across all observed transitions where B > C, with D incrementing by 1 in every case.

## TK03-008

When V1 is opened and tank A is less than tank B (A < B), the level deltas are [0, 1, 0, -1]. This means tank B increases by 1, tank D decreases by 1, while tanks A and C remain unchanged. The rule applies only when A < B, and all updates are applied simultaneously with zero clamping.

## TK03-009

When the action is V3 and the comparison between tanks C and D is LOW (C < D), the next state is computed by adding [0,1,1,0] to each tank's level, clamping negative values to zero.

## TK03-010

When the action is V1 and tanks A and B are equal, the next state is calculated by adding 1 to tank A, subtracting 1 from tank B and C, and leaving tank D unchanged. All values are clamped to zero if negative.

## TK03-011

When V1 is opened and tank A's level is higher than tank B's (HIGH), tank A increases by 1 while tanks B, C, and D remain unchanged. This rule applies to all before states where A > B, as observed in the transitions.
