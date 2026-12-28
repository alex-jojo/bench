# L1 Skill Library

## TK01-001

When V3 is opened and tank C's level is less than tank D's level (C < D), subtract 1 from tank A, leave tank B unchanged, subtract 1 from tank C, and add 1 to tank D. All values are clamped to zero if negative.

## TK01-002

When the action is V1 and the comparison between tanks A and B is LOW (A < B), the next state is calculated by applying the delta [-1, 1, -1, 0] to all four tanks, ensuring no tank level is negative.

## TK01-003

When V2 is opened and tank B is lower than tank C (B < C), the next state is computed by subtracting 1 from B, adding 1 to C, and subtracting 1 from D, with all values clamped to zero if negative.

## TK01-004

When the levels of tanks C and D are equal, opening valve V3 increases the level of tank D by 1, leaving all other tanks unchanged.

## TK01-005

When the levels of tanks B and C are equal before opening V2, the valve increases tank C by 1. The other tanks remain unchanged. This rule is derived from the consistent pattern in the observed transitions where B equals C, resulting in a +1 delta for C.

## TK01-006

When A and B are equal, opening V1 increases B by 1, leaving other tanks unchanged. The rule applies if before[A] == before[B], with delta [0,1,0,0] applied to all four tanks, clamped to zero if negative.

## TK01-007

When the action is V2 and the before state shows B > C (HIGH), the next state is computed by adding 1 to B and 1 to D, while A and C remain unchanged. All values are clamped to zero if negative.

## TK01-008

When action V1 is applied and the level of tank A is higher than tank B (A > B), the resulting state is calculated by increasing A by 1, leaving B unchanged, increasing C by 1, and leaving D unchanged. All values are clamped to zero if negative.

## TK01-009

When action V3 is applied and tank C is higher than tank D (C > D), the delta is [1,0,1,0], meaning tank A increases by 1, tank C increases by 1, while tanks B and D remain unchanged. This rule applies to all transitions where C > D before the action, as evidenced by the consistent delta across observed cases.
