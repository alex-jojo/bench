# L1 Skill Library

## TK05-001

When the action is V1 and the levels of tanks A and B are equal, the next state is computed by decreasing tank A by 1 and leaving all other tanks unchanged. This rule applies specifically when A equals B, as observed in all provided transitions where V1 was opened, resulting in a level delta of [-1, 0, 0, 0].

## TK05-002

When the action is V2 and the level of tank B equals the level of tank C, the next state is calculated by decreasing tank A by 1, leaving tank B unchanged, increasing tank C by 1, and decreasing tank D by 1. If any resulting level is below zero, it is set to zero.

## TK05-003

When the action is V1 and the before state has A less than B, the next state is calculated by decreasing A by 1, increasing C by 1, and leaving B and D unchanged.

## TK05-004

When the action is V1 and the before state has A > B, the next_state is [max(0, A-1), max(0, B+1), C, max(0, D+1)].

## TK05-005

When the action is V3 and the level of tank C is higher than tank D in the before state, the next state is calculated by decreasing tank B and D by 1 each, while keeping tanks A and C unchanged. This rule applies specifically to the condition where C > D, and other cases are left unspecified.

## TK05-006

When the action is V3 and the level of tank C is higher than tank D (before[C] > before[D]), the next state is computed by subtracting 1 from tank B while leaving other tanks unchanged. This rule applies specifically to the observed effect where the delta is [0, -1, 0, 0], and other cases remain open.

## TK05-007

When action is V3 and before state has C < D, next_state[A] = before[A], next_state[B] = before[B] - 1, next_state[C] = before[C] + 1, next_state[D] = before[D] + 1. Otherwise, the rule is not applicable.

## TK05-008

When the action is V3 and tanks C and D are equal, the next state increases D by 1. All other cases are unspecified.

## TK05-009

When the action is V2 and the level of tank B exceeds tank C (B > C), the next state is computed by increasing tank C by 1 while keeping tanks A, B, and D unchanged. This rule applies specifically to the condition where B > C, and other cases are left open.

## TK05-010

When the action is V2 and the level of tank B is less than tank C (B < C), the next state increases tank A and C by 1 while keeping B and D unchanged. This applies specifically when the comparison between B and C is LOW, resulting in a level delta of [1,0,1,0]. Other cases are left open.
