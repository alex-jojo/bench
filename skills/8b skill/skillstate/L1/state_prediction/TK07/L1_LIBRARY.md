# L1 Skill Library

## TK07-001

When the action is V2 and tanks B and C are equal, the next state is computed by decreasing tank A by 1, leaving B and C unchanged, and increasing tank D by 1. All values are clamped to zero if negative.

## TK07-002

When the action is V2 and the level of tank B is less than tank C, the next state is computed by subtracting 1 from A, adding 1 to B, subtracting 1 from C, and leaving D unchanged.

## TK07-003

When the action is V1 and tank B's level is higher than tank A's level, the next state is [A, B-1, C, D]. Otherwise, the levels remain unchanged.

## TK07-004

When the action is V3 and tank C's level is less than tank D's level, the next state is computed by decreasing tank B by 1 while keeping tanks A, C, and D unchanged.

## TK07-005

When the action is V1 and the before state has A > B, the next state is calculated by subtracting 1 from B, adding 1 to C, and leaving A and D unchanged. This rule applies specifically when the comparison between A and B is HIGH (A > B), as evidenced by consistent delta patterns across all transitions where this condition holds.

## TK07-006

When the action is V2 and tank B's level is higher than tank C's level, the next state for tanks A, B, C, D will be [A, B, C-1, D].

## TK07-007

When the action is V1 and the comparison case (A > B) is HIGH, the next state is calculated by adding 1 to tank C, while tanks A, B, and D remain unchanged.

## TK07-008

When the action is V2 and the before state has B < C, the next_state is computed by adding 0 to A, 1 to B, -1 to C, and 0 to D. This rule applies specifically to V2's LOW comparison case, where B is less than C, and is tentative as it is based on a single example.

## TK07-009

When the action is V3 and the levels of tanks C and D are equal, the next state is computed by adding 0 to A, 1 to B, 1 to C, and 0 to D.

## TK07-010

When the action is V3 and the comparison between C and D is HIGH (C > D), the next state is calculated by adding 1 to A, subtracting 1 from B, adding 1 to C, and leaving D unchanged. All values are clamped to zero if negative.

## TK07-011

When the action is V3 and in the before state, tank C's level is greater than tank D's level, the next state is computed by adding 1 to A, 0 to B, 1 to C, and 0 to D.

## TK07-012

When the action is V1 and tanks A and B are equal, the next state is calculated by increasing A and B by 1, leaving C unchanged, and decreasing D by 1, with all values clamped to zero if negative. This rule applies exclusively when A equals B before the action, and other cases are left unspecified.
