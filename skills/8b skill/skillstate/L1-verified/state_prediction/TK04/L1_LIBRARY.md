# L1 Skill Library

## TK04-001

When the action is V1 and the levels of tanks A and B are equal, the next state is calculated by decreasing tank A by 1, increasing tank C by 1, and leaving tanks B and D unchanged. This rule applies specifically to the condition where A equals B before the action, and other cases are left unspecified.

## TK04-002

When the action is V3 and the comparison between tanks C and D is HIGH (C > D), the next state is calculated by subtracting 1 from tank B, adding 1 to tank D, and leaving tanks A and C unchanged. This applies uniformly across all cases where the initial C level exceeds D, ensuring consistent delta values of [0, -1, 0, +1] for all four tanks.

## TK04-003

When the action is V2, the next state's fourth tank (D) increases by 1, while all other tanks remain unchanged. This applies unconditionally based on the observed transitions where D always increments by 1 regardless of the before state, indicating a direct +1 delta for D.

## TK04-004

When the action is V3 and the levels of tanks C and D are equal, the next state increases tank D by 1 while keeping all other tanks unchanged.

## TK04-005

When the action is V1 and the before state has A < B, the next state is [A, B+1, C, D]. Otherwise, the rule does not apply. Changes to other tanks (C and D) are unspecified and may vary, leaving those cases open. The rule is consistent with 18 examples but contradicted by 10 counterexamples where A ≥ B, showing changes outside the rule's scope. The uncertain case involves scenarios where the condition is unmet but next_state alters C/D, which the rule does not address. The rule remains valid only for the specified condition, with other outcomes left unobserved.

## TK04-006

When action V2 is applied and B equals C, tanks B and C increase by 1 while A and D remain unchanged. For B ≠ C, evidence shows inconsistent D behavior: some cases show D increasing by 1, others show no change. The rule remains uncertain for B ≠ C due to conflicting counterexamples. Positive examples confirm B=C behavior, but B≠C cases lack a consistent pattern. All other scenarios are left open. The update for B=C is [0,1,1,0], while B≠C cases exhibit variable D changes without a defined rule.

## TK04-007

When the action is V2 and the level of B is greater than C, the next state is calculated by increasing A by 1, decreasing B by 1, increasing C by 1, and leaving D unchanged. This applies specifically when B > C, ensuring the delta vector [1, -1, 1, 0] is applied to all tanks simultaneously. Other comparison cases (B = C or B < C) are not covered by this rule and may involve different deltas, but the provided evidence only confirms the B > C condition and its corresponding delta vector.

## TK04-008

When the action is V1 and the comparison between tanks A and B is HIGH (A > B), the next state is calculated by adding 1 to tank A, leaving B unchanged, subtracting 1 from tank C, and adding 1 to tank D. This rule applies specifically when A > B, as all observed examples satisfy this condition.

## TK04-009

When the action is V3 and the before state has tank C's level less than tank D's level, the next state is calculated by increasing tank A by 1, leaving tank B unchanged, increasing tank C by 1, and decreasing tank D by 1.
