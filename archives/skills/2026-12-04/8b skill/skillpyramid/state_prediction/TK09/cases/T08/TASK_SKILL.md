# Valve Comparison Effect Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve based on comparison states between connected tanks and fixed effect rules.

## Possible Strategies
1. Identify the valve's connected tanks (V1: A & B)
2. Confirm the comparison state (EQUAL) between connected tanks
3. Apply V1's EQUAL case rules: no changes to any tanks
4. Verify all levels remain non-negative (already satisfied)

## Retrieved Lessons
- Valve V1's EQUAL case results in no changes to any tanks according to the trajectory data.

## Execution Checklist
- Verify the comparison is EQUAL between A and B (7 == 7)
- Apply V1's EQUAL case rule: no changes to tanks A, B, C, or D
- Confirm all levels remain non-negative (no adjustments needed)

## Cautions
- The EQUAL case for V1 always results in no changes regardless of tank levels
- Ensure no other valves are activated (only V1 is opened)

Current observations and environment feedback always override this skill.