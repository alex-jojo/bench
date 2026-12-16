# L1 Skill Library

## TK11-001

When the action is V1 and the before state has A equal to B, the next state is [A-1, B+1, C, D]. Otherwise, the rule does not apply.

## TK11-002

When the action is V3 and the third tank (C) is greater than the fourth tank (D), the next state is calculated by subtracting 1 from the second (B) and third (C) tanks, leaving the first (A) and fourth (D) tanks unchanged. All values are clamped to zero if negative.

## TK11-003

When the action is V2 and the level of tank B is less than tank C, the next state is calculated by decreasing tank B by 1 and increasing tank D by 1, while tanks A and C remain unchanged.

## TK11-004

When the action is V3 and the levels of tanks C and D are equal, the next state is calculated by subtracting 1 from tank B, adding 1 to tank C, and subtracting 1 from tank D, while tank A remains unchanged. All values are clamped to zero if they go below zero.

## TK11-005

When the action is V2 and the level of tank B is higher than tank C, the next state for all tanks remains unchanged except tank D, which decreases by 1.

## TK11-006

When the action is V2 and the comparison between tanks B and C is HIGH (B > C), the next state remains unchanged with all level deltas equal to zero. This applies specifically when V2 is opened under this condition, leaving all tank levels unaffected.

## TK11-007

When the action is V2 and the comparison between B and C is LOW (B < C), the next state is [A, B, C, D+1].

## TK11-008

When the action is V1 and the level of tank A is greater than tank B, the next state increases tank B by 1 while leaving tanks A, C, and D unchanged. This rule applies specifically to the condition where A > B, and the delta vector is [0, +1, 0, 0] for all four tanks in [A, B, C, D] order.

## TK11-009

When the action is V3 and the level of tank C is less than the level of tank D (C < D), the next state is calculated by increasing tank B by 1 and leaving other tanks unchanged. This rule applies exclusively to the specified condition, with all other cases left open.

## TK11-010

When the action is V1 and the comparison between tanks A and B is LOW (A < B), the next state is calculated by adding 1 to tank A, subtracting 1 from tank B, and leaving tanks C and D unchanged, with all values clamped to zero if negative.

## TK11-011

When the action is V2 and the before state has B equal to C, the next state is calculated by adding 1 to A, subtracting 1 from B, leaving C unchanged, and adding 1 to D. Other cases are left open.
