# L1 Skill Library

## TK11-001

When the action is V1 and the before state has A equal to B, the next state is [A-1, B+1, C, D]. Otherwise, the rule does not apply.

## TK11-002

When the action is V3, the next state is determined by comparing the third (C) and fourth (D) tanks. If C > D, subtract 1 from the second (B) and third (C) tanks. If C ≤ D, add 1 to the second (B) tank. All values are clamped to zero if negative. This rule aligns with consistent examples and counterexamples where B changes directly based on the comparison between C and D, while C and D remain unaffected in the C ≤ D case. The original claim about subtracting from D and adding to C was incorrect, as counterexamples show no change to D and no addition to C in those scenarios. The rule now correctly captures the observed behavior in both groups of examples.

## TK11-003

When the action is V2 and the level of tank B is less than tank C, the next state is calculated by decreasing tank B by 1 and increasing tank D by 1, while tanks A and C remain unchanged.

## TK11-004

When the action is V3 and the levels of tanks C and D are equal, the next state is calculated by subtracting 1 from tank B, adding 1 to tank C, and subtracting 1 from tank D, while tank A remains unchanged. All values are clamped to zero if they go below zero. If C and D are not equal, the rule does not specify changes, leaving those cases open. All updates apply simultaneously and independently to all four tanks regardless of their values, with no additional conditions or exceptions observed in the evidence provided.

## TK11-005

When the action is V2 and the level of tank B is higher than tank C, the next state for all tanks remains unchanged except tank D, which decreases by 1.

## TK11-006

When the action is V2 and the comparison between tanks B and C is HIGH (B > C), the next state for tank D decreases by 1, while tanks A, B, and C remain unchanged. This applies specifically when V2 is opened under this condition, affecting only tank D's level by -1 while preserving others. The rule is derived from consistent patterns in cross_feedback examples where B > C consistently triggered a -1 delta for D, contradicting the original claim of zero deltas for all tanks. The skill now reflects the observed delta vector [0, 0, 0, -1] for V2 under HIGH B > C condition, aligning with 23 counterexamples and 1 positive example, leaving other cases unobserved due to insufficient data.

## TK11-007

When the action is V2 and the comparison between B and C is LOW (B < C), the next state is [A, max(B-1, 0), C, D+1].

## TK11-008

When the action is V1 and the level of tank A is greater than tank B, the next state increases tank B by 1 while leaving tanks A, C, and D unchanged. This rule applies specifically to the condition where A > B, and the delta vector is [0, +1, 0, 0] for all four tanks in [A, B, C, D] order.

## TK11-009

When the action is V3 and the level of tank C is less than the level of tank D (C < D), the next state increases tank B by 1 and leaves all other tanks unchanged. This rule applies exclusively to the specified condition, with all other cases left open.

## TK11-010

When the action is V1 and the comparison between tanks A and B is LOW (A < B), the next state is calculated by adding 1 to tank A, subtracting 1 from tank B, and adding 1 to tank D, with all values clamped to zero if negative.

## TK11-011

When the action is V2 and the before state has B equal to C, the next state is calculated by adding 1 to A, subtracting 1 from B, leaving C unchanged, and adding 1 to D. Other cases are left open.
