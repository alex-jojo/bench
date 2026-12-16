# L1 Skill Library

## TK03-001

When the action is V2 and the before state has B < C (i.e., before[1] < before[2]), the next state is calculated by subtracting 1 from A, subtracting 1 from B, adding 1 to C, and leaving D unchanged. All values are clamped to zero if negative.

## TK03-002

When the action is V2 and the level of tank B equals the level of tank C, the next state is computed by decreasing tank A by 1, tank B remains unchanged, tank C decreases by 1, and tank D remains unchanged.

## TK03-003

When the action is V3 and the before state has tanks C and D equal (before[2] == before[3]), the next state is [before[0]-1, before[1], before[2]-1, before[3]]. This rule applies exclusively to this condition, as all observed transitions meet C=D and result in A and C decreasing by 1 while B and D remain unchanged.

## TK03-004

When the action is V2 and the level of tank B is less than tank C, the next state is calculated by decreasing tank A by 1, leaving tank B unchanged, increasing tank C by 1, and leaving tank D unchanged. Otherwise, the rule does not apply.

## TK03-005

When the action is V3 and the comparison between tanks C and D (before state) is LOW (C < D), the next state is computed by subtracting 1 from tank A, adding 1 to tank B, adding 1 to tank C, and leaving tank D unchanged. This rule applies exclusively to the specified condition and action.

## TK03-006

When the action is V3, the next_state is calculated by decreasing the third tank's level by 1 while leaving the others unchanged, regardless of the comparison between tanks C and D. This applies when the before state has tanks C and D with any relationship, and the delta is [0, 0, -1, 0].

## TK03-007

When the action is V2, the next_state is determined by checking the comparison between tanks B and C. If B is higher than C (HIGH), the delta is [0,0,0,1], increasing tank D by 1 while keeping others unchanged. If B equals C (EQUAL), the delta is [0,0,0,1]. If B is lower than C (LOW), the delta is [0,0,0,1]. This pattern holds across all transitions where V2 is opened, consistently increasing D by 1 regardless of B and C's relationship.

## TK03-008

When the action is V1 and the comparison case between tanks A and B is LOW (A < B), the next state is calculated by adding 1 to B and subtracting 1 from D, while A and C remain unchanged. This rule applies exclusively to the specified condition and assumes no other changes to the system.

## TK03-009

When the action is V3 and the comparison between tanks C and D is LOW (C < D), the next state is calculated by adding 1 to tanks B and C, and leaving tanks A and D unchanged.

## TK03-010

When the action is V1 and tanks A and B are equal, the next state is computed by adding [1, -1, -1, 0] to the before state, clamping each value to zero. Other cases are left open.

## TK03-011

When the action is V1 and the before state has A > B, the next state is [A+1, B, C, D].
