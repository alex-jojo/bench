# L1 Skill Library

## TK09-001

When the action is V3 and the before state has C equal to D, the next state is computed by subtracting 1 from A and B, adding 1 to C, and leaving D unchanged. This rule applies only when C and D are equal in the before state, ensuring the delta vector [-1,-1,1,0] is applied to all four tanks simultaneously. Other cases remain unspecified and are not governed by this rule.

## TK09-002

When the action is V3 and the level of tank C is less than tank D, the next state is calculated by decreasing tank A by 1, leaving tanks B and C unchanged, and increasing tank D by 1.

## TK09-003

When the action is V2 and the levels of B and C are equal, the next state is computed by decreasing A by 1 (but not below 0), leaving B unchanged, increasing C by 1 (but not above its original value), and leaving D unchanged. Other cases are not specified. The rule applies only when B and C are equal, and changes to other tanks are unspecified when this condition is not met. The skill's description does not cover scenarios where B ≠ C, leading to counterexamples where D or other tanks change unexpectedly. The exact update is [A-1, B, C+1, D] only when B=C, with all values clamped to non-negative integers.

## TK09-004

When the action is V1 and the comparison between tanks A and B is LOW (A < B), the next state is calculated by decreasing B and C by 1, while A and D remain unchanged. This applies specifically to the condition where A < B, and other cases (A > B or A = B) are left unobserved.

## TK09-005

When the action is V1 and the before state has A greater than B, the next state is calculated by keeping A unchanged, decreasing B by 1, and increasing C and D by 1 each. Other cases are not specified.

## TK09-006

When the action is V1 and the before state has A equal to B, the next state decreases tank C by 1 while leaving A, B, and D unchanged. The exact update is [0, 0, -1, 0]. This condition is supported by positive examples where A=B and C decreases. Counterexamples where A≠B show changes outside the rule's scope, but these are not contradictions since the rule only applies when A=B. Other scenarios remain unobserved and unspecified. The evidence confirms consistency for A=B cases, while A≠B cases are left open due to lack of defined behavior. The rule's scope is strictly limited to A=B, with no claims about changes when A≠B. The update is deterministic for A=B, but other changes are unverifiable. The skill's condition is fully validated by in_bucket examples and cross_feedback counterexamples where A≠B violate the rule's scope. The exact update for A=B is [0, 0, -1, 0].

## TK09-007

When the action is V2 and the level of tank B is less than tank C (B < C), the next state increases tank D by 1 while leaving tanks A, B, and C unchanged. This is determined by comparing B and C before the action, applying a fixed delta of [0, 0, 0, 1] for the LOW comparison case, and ensuring all updates are applied simultaneously with zero as the lower bound.

## TK09-008

When the action is V3 and the before state has C greater than D, the next state is calculated by increasing the third tank's level by 1 and leaving the others unchanged. If C is not greater than D, the rule does not apply, and changes to other tanks may occur, but these cases are not covered by this skill's condition. The skill's update only guarantees the specified change when C > D, with no constraints on other scenarios. The exact update for the full result is [A, B, C, D] → [A, B, C+1, D], with unaffected values preserved. Other cases remain unobserved and unspecified. The rule is consistent with 12 examples and contradicted by none, but counterexamples exist where the condition is not met, making those cases uncertain or invalid for this skill.

## TK09-009

When the action is V1 and the comparison between tanks A and B is HIGH (A > B), the next state is calculated by subtracting 1 from tank B, adding 1 to tanks C and D, and leaving tank A unchanged. This rule applies specifically to the condition where A > B, and other cases are left open.

## TK09-010

When the action is V2 and the level of tank B is higher than tank C, the next state is calculated by increasing B by 1, decreasing C by 1, and increasing D by 1, while A remains unchanged.

## TK09-011

When the action is V2, the next state is determined by comparing tanks B and C. If B < C, D increases by 1. If B == C, C increases by 1 and D increases by 1. If B > C, B increases by 1 and D increases by 1. All changes are applied simultaneously, with levels clamped to zero if negative.
