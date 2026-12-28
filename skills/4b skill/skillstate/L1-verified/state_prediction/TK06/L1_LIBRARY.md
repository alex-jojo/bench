# L1 Skill Library

## TK06-001

When V1 is opened, the change depends on the comparison between tanks A and B. If A > B (HIGH), A increases by 1, C decreases by 1, and D increases by 1. If A = B (EQUAL), B decreases by 1 and C decreases by 1. If A < B (LOW), A decreases by 1, and no other tanks change. All updates apply simultaneously, with levels capped at zero.

## TK06-002

When V1 is opened and tanks A and B are equal, the next state is computed by subtracting 1 from tanks B and C, leaving A and D unchanged. The rule applies only when A equals B before the action.

## TK06-003

When V2 is opened and tank B's level is higher than tank C's level, tank C increases by 1 and tank D decreases by 1, with all levels clamped to zero if negative.

## TK06-004

When action is V2 and before[B] > before[C], next_state is before with C increased by 1 and D decreased by 1 (delta [0,0,1,-1]).

## TK06-005

When V3 is opened and tank C is higher than tank D (HIGH), tank B increases by 1, tank C decreases by 1, and tank D increases by 1, while tank A remains unchanged. This rule applies when the comparison between C and D is HIGH, as evidenced by the consistent delta [0,1,-1,1] across all transitions.

## TK06-006

When V3 is opened and the comparison between tanks C and D is LOW (C < D), the next state is computed by adding [0, 1, 0, -1] to the before state, clamping all values to zero if negative.

## TK06-007

When the action is V2 and the level of tank B is less than the level of tank C (B < C), the next state is calculated by adding the delta vector [1, 0, -1, -1] to the before state, with each tank's level clamped to zero if negative.

## TK06-008

When V1 is opened, the delta for tanks A, B, C, D is determined by the comparison between A and B. If A > B, deltas are +1, 0, -1, +1. If A ≤ B, deltas are -1, 0, 0, 0. All updated levels are clamped to zero if negative. This rule applies regardless of the initial comparison state.

## TK06-009

When the action is V2, the next state is determined by the comparison between tanks B and C. If B equals C (EQUAL), the delta is [1, 0, 0, 0]. If B exceeds C (HIGH), the delta is [0, 0, 1, -1]. If B is less than C (LOW), the delta is [1, 0, -1, -1]. This rule separates in_bucket examples (where B=C or B>C) from cross_feedback counterexamples (where B < C), aligning with observed changes in both groups. The condition on before is the comparison between B and C, and the exact update for the full result is applied to all four tanks simultaneously, with unaffected values remaining unchanged.

## TK06-010

When V3 is opened and tanks C and D are equal, the next state is the before state plus a delta of [1,0,0,0], with each tank's level clamped at zero.
