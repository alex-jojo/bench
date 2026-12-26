# CODEOWNERS PATH ANALYSIS

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path based on directory structure and condition precedence.

## Possible Strategies
1. Check if the path meets condition a (payments directory after sdk/src/)
2. If not, check condition b (path starts with sdk/tests/)
3. If not, check for generated, v2, or models directories
4. If not, check if filename ends with .py
5. Apply default team if no conditions match

## Retrieved Lessons
- CO-co07-h01: Payments directory after sdk/src/ maps to @example/payments
- CO-co07-h15: Condition a takes precedence over other conditions
- CO-co07-h18: Generated directories map to @example/core when higher precedence conditions fail

## Execution Checklist
1. Split path into components
2. Check if directory after sdk/src/ is payments (condition a)
   - If true, return @example/payments
3. Check if path starts with sdk/tests/ (condition b)
   - If true, return @example/quality
4. Check for any directory component that is generated, v2, or models (conditions c/d/e)
   - If true, return @example/payments (based on example evidence)
5. Check if filename ends with .py (condition f)
   - If true, return @example/core
6. If none of the above, return @example/core

## Cautions
- Conditions must be evaluated in strict order
- Generated directories only apply if higher precedence conditions fail
- Ambiguities in condition application may require re-evaluation of the path structure
- Always prioritize condition a when applicable