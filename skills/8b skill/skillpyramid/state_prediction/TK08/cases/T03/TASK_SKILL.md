# Valve Comparison Effects for V2 (EQUAL)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening V2 when B and C tanks are equal, applying fixed rules for EQUAL comparisons.

## Possible Strategies
1. Verify B and C levels are equal (1 vs 1 in this case)
2. Apply V2's tank changes (B and C) for EQUAL comparison
3. Clamp negative values to zero and report final [A,B,C,D]

## Retrieved Lessons
- valve-comparison-effects: For V2's EQUAL case, B and C tanks show no change. This is a fixed rule that applies regardless of other tank levels.

## Execution Checklist
- Verify B (1) and C (1) are equal before applying valve effects
- Apply V2's EQUAL rule: No change to B or C tanks
- Confirm A (4) and D (9) remain unchanged as they are not connected to V2
- Ensure all values are nonnegative (already satisfied in this case)

## Cautions
- Assumes valve change rules are fixed as defined in valve-comparison-effects
- Requires exact verification of comparison state (B=C) before applying rules
- No clamping needed here as all levels remain nonnegative

Current observations and environment feedback always override this skill.