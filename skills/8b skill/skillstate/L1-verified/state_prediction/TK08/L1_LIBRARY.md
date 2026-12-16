# L1 Skill Library

## TK08-001

When the action is V2 and the level of tank B equals the level of tank C in the before state, the next state is calculated by subtracting 1 from tanks A and B, while tanks C and D remain unchanged. This rule applies specifically when B and C are equal, leaving other cases unspecified.

## TK08-002

When the action is V3 and the level of tank C is less than tank D (C < D), the next state is calculated by decreasing A by 1, leaving B unchanged, decreasing C by 1, and increasing D by 1. If any resulting level is negative, it is set to zero. This rule applies exclusively to the condition where C < D; other cases are left unspecified.

## TK08-003

When the action is V3 and the level of tank C is greater than tank D, the next state is computed by decreasing tank A and D by 1, while tanks B and C remain unchanged. Otherwise, the state remains the same.

## TK08-004

When action is V3, if C < D, next_state is [A-1, B, C-1, D+1] (with min 0). If C >= D, next_state is [A-1, B, C, D-1] (with min 0). The rule aligns with all positive examples and counterexamples, showing consistent A and D changes while C remains unaffected. Uncertainty remains for cases where C = D, as no evidence is provided for those conditions. The exact update for C < D is [-1, 0, -1, +1], and for C >= D is [-1, 0, 0, -1].","counts":{"consistent":4,"contradicted":0,"unknown":0},"in_bucket":[{"before":[2,7,0,13],"action":"V3","prediction":[1,7,0,14],"expected":[1,7,0,14]},{"before":[1,8,0,7],"action":"V3","prediction":[0,8,0,8],"expected":[0,8,0,8]},{"before":[8,9,0,7],"action":"V3","prediction":[7,9,0,8],"expected":[7,9,0,8]},{"before":[4,7,0,10],"action":"V3","prediction":[3,7,0,11],"expected":[3,7,0,11]}],"cross_counts":{"counterexample":15,"no_counterexample":19,"uncertain":0}}]}

## TK08-005

When the action is V2 and the before state has B > C, the next state is computed by subtracting 1 from A, adding 1 to B, subtracting 1 from C, and leaving D unchanged. This rule applies exclusively to the specified condition, ensuring all four tank levels are adjusted simultaneously based on the comparison between B and C before the valve opens. The rule is consistent with all positive examples where B > C, but contradicted by cross-feedback cases where B ≤ C, which incorrectly apply the same change vector despite violating the condition. The rule remains valid for cases where B > C, with no observed exceptions in the provided data set. Uncertainty persists for cases where B = C or B < C, as no explicit rules govern those scenarios. The exact update for B > C is [A-1, B+1, C-1, D].

## TK08-006

When the action is V2 and the level of tank B is higher than tank C, the next state is calculated by decreasing tank A by 1, increasing tank B by 1, decreasing tank C by 1, and leaving tank D unchanged. This rule applies specifically to the condition where B > C, and other cases are left open.

## TK08-007

When the action is V2 and the level of tank B is less than tank C (B < C), the next state is calculated by decreasing B by 1 while keeping A, C, and D unchanged. This applies specifically when the before state satisfies B < C, ensuring the delta [0, -1, 0, 0] is applied to all four tanks simultaneously.

## TK08-008

When the action is V1, the next state depends on the comparison between tanks A and B. If A > B (HIGH), B increases by 1 and D remains unchanged. If A ≤ B (EQUAL or LOW), B decreases by 1 and D increases by 1. This rule accounts for all observed transitions, including counterexamples, by varying the delta based on the initial comparison case between A and B.

## TK08-009

When V3 is opened and tank C's level is less than tank D's (before[2] < before[3]), tank A decreases by 1, tank C decreases by 1, and tank D increases by 1. Tank B remains unchanged. This update is consistent across all valid examples, though some edge cases (e.g., A reaching zero) may produce apparent contradictions. The rule applies strictly to C < D conditions, with no effect on B. Uncertainty remains for cases where C ≥ D, as no clear pattern emerges for A and B in such scenarios.

## TK08-010

When the action is V3 and the comparison between tanks C and D is HIGH (C > D), the next state is calculated by applying a delta of [0, 0, 0, -1] to all four tanks, clamping any resulting level below zero to zero.

## TK08-011

When the action is V2 and the before state has B > C, the next state is calculated by decreasing A by 1, increasing B by 1, decreasing C by 1, and leaving D unchanged. This rule applies specifically to the condition where B exceeds C, with other scenarios left unspecified. The change vector is [-1, +1, -1, 0].

## TK08-012

When the action is V1 and the level of tank A is greater than tank B, the next state for tanks A, B, C, D will be [A, B+1, C, D].

## TK08-013

When the action is V1 and the before state has A equal to B, the next state is [A+1, B-1, C-1, D].

## TK08-014

When the action is V3 and the levels of tanks C and D are equal, the next state is A increases by 1 while B, C, and D remain unchanged. This rule applies specifically to the condition where C equals D, and other scenarios are left unspecified.
