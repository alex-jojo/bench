# L1 Skill Library

## TK09-001

When the action is V3 and the before state has C equal to D, the next state is computed by subtracting 1 from A and B, adding 1 to C, and leaving D unchanged. This rule applies only when C and D are equal in the before state, ensuring the delta vector [-1, -1, 1, 0] is applied to all four tanks simultaneously.

## TK09-002

When the action is V3 and the level of tank C is less than tank D, the next state is calculated by decreasing tank A by 1, leaving tanks B and C unchanged, and increasing tank D by 1.

## TK09-003

When the action is V2 and the levels of B and C are equal, the next state is computed by decreasing A by 1 (but not below 0), leaving B unchanged, increasing C by 1 (but not above the original value), and leaving D unchanged. Other cases are not specified.

## TK09-004

When the action is V1 and the comparison between tanks A and B is LOW (A < B), the next state is calculated by decreasing B and C by 1, while A and D remain unchanged. This applies when the specified valve V1 is opened, and the condition A < B holds in the before state.

## TK09-005

When the action is V1 and the before state has A greater than B, the next state is calculated by keeping A unchanged, decreasing B by 1, and increasing C and D by 1 each.

## TK09-006

When the action is V1 and the before state has A equal to B, the next state is calculated by subtracting 1 from tank C, leaving A, B, and D unchanged.

## TK09-007

When the action is V2 and the level of tank B is less than tank C (B < C), the next state increases tank D by 1 while leaving tanks A, B, and C unchanged. This is determined by comparing B and C before the action, applying a fixed delta of [0, 0, 0, 1] for the LOW comparison case, and ensuring all updates are applied simultaneously with zero as the lower bound.

## TK09-008

When the action is V3 and the before state has C greater than D, the next state is calculated by increasing the third tank's level by 1 and leaving the others unchanged.

## TK09-009

When the action is V1 and the comparison between tanks A and B is HIGH (A > B), the next state is calculated by adding 1 to tanks C and D while leaving A and B unchanged. This rule applies specifically to the condition where A > B, and other cases are left open.

## TK09-010

When the action is V2 and the level of tank B is higher than tank C, the next state is calculated by increasing B by 1, decreasing C by 1, and increasing D by 1, while A remains unchanged.

## TK09-011

When the action is V2, the next state is calculated by adding 1 to the levels of tanks B and C, while leaving tanks A and D unchanged.
