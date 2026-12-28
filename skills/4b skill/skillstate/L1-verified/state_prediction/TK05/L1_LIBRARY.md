# L1 Skill Library

## TK05-001

When the before state has A equal to B, opening V1 decreases A by 1, leaving B, C, and D unchanged.

## TK05-002

When valve V2 is opened and the levels of tanks B and C are equal (EQUAL), the resulting changes are [-1, 0, 1, -1] applied to tanks A, B, C, D respectively. This rule is strictly validated for B=C, with no evidence of exceptions. Other comparison cases (HIGH, LOW) remain untested and are not included in the rule's scope.

## TK05-003

When V1 is opened and the level of tank A is less than tank B (A < B), the resulting changes are A decreases by 1, B remains the same, C increases by 1, and D remains unchanged. This applies to all transitions where the before state satisfies A < B, leading to the observed delta of [-1, 0, 1, 0] across all four tanks.

## TK05-004

When V1 is activated and tank A's level is higher than tank B's, the next state is computed by subtracting 1 from A, adding 1 to B, leaving C unchanged, and adding 1 to D. All values are clamped to zero if negative.

## TK05-005

When V3 is opened and tank C's level is higher than tank D's level (C > D), the delta for C is 0 and for D is -1, while tanks A and B remain unchanged. The resulting levels are calculated as max(0, before[i] + delta[i]) for each tank.

## TK05-006

When action V3 is applied and the comparison between tanks C and D is HIGH (C > D), the level deltas are [0, -1, 0, 0]. This means tank B decreases by 1, while tanks A, C, and D remain unchanged. All levels are capped at zero if negative.

## TK05-007

When V3 is opened and the comparison between tanks C and D is LOW (C < D), the next state is calculated by applying a delta of [0, -1, +1, +1] to the before state, clamping all values to zero if negative.

## TK05-008

When V3 is opened and tanks C and D are equal, tank D increases by 1.

## TK05-009

When V2 is opened, tank C increases by 1, and other tanks remain unchanged. The delta is [0,0,1,0], applied regardless of the comparison between B and C. This rule applies exclusively when V2 is activated, with no changes to other tanks. If a resulting level is below zero, set it to zero. The original rule's condition (B ≥ C) is invalid based on evidence, as counterexamples show the rule applies even when B < C, and some cases violate the exclusive condition.

## TK05-010

When V2 is opened, if the level of tank B is less than the level of tank C (B < C), then each tank's level is updated as follows: A increases by 1, B remains the same, C increases by 1, and D remains unchanged. All values are clamped to zero if negative.
