# L1 Skill Library

## TK10-001

When the action is V1 and the level of tank A is less than the level of tank B, the next state is calculated by decreasing tank B by 1 and increasing tank D by 1, while tanks A and C remain unchanged. All values are clamped to zero if they become negative.

## TK10-002

When the action is V2 and the before state has B equal to C, the next_state is [A, B-1, C, D+1].

## TK10-003

When the action is V3 and the level of tank C is less than tank D (C < D), the next state is calculated by decreasing tank D's level by 1, while all other tanks remain unchanged. This rule applies specifically to the observed effect where only D's level changes by -1, based on the consistent pattern in the provided transitions where C < D in all cases.

## TK10-004

When the action is V2 and the level of tank B is less than or equal to the level of tank C, the next state increases tank D by 1 while leaving tanks A, B, and C unchanged. This applies when the comparison between B and C is LOW (B < C) or EQUAL (B = C), with the change vector [0,0,0,1] applied to all four tanks simultaneously.

## TK10-005

When the action is V3 and the comparison between C and D is HIGH (C > D), the next state is computed by increasing B by 1, decreasing C by 1, and leaving A and D unchanged. This applies consistently across all observed transitions where C > D, resulting in a level delta of [0,1,-1,0].

## TK10-006

When the action is V1 and the levels of tanks A and B are equal, opening V1 increases tank B by 1 while leaving other tanks unchanged. This rule applies specifically when A equals B, with no other conditions or variations observed in the provided examples.

## TK10-007

When the action is V2 and the level of tank B is higher than tank C, the next state is calculated by increasing tank A by 1, decreasing tank B by 1, leaving tank C unchanged, and decreasing tank D by 1. If the condition is not met, the rule does not apply.

## TK10-008

When the action is V1 and the level of tank A is greater than tank B, the next state is computed by increasing tank A by 1, leaving tank B unchanged, decreasing tank C by 1, and increasing tank D by 1. If any resulting level is negative, it is set to zero.

## TK10-009

When the action is V1 and the before state has A > B, the next state is [A+1, B, C, D+1]. Otherwise, the effect is undefined.

## TK10-010

When the action is V3 and the level of tank C equals the level of tank D, the next state is calculated by increasing tanks A and B by 1, leaving tank C unchanged, and decreasing tank D by 1. Otherwise, the rule does not apply.
