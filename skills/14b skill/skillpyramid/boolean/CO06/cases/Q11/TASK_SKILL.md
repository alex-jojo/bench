# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into CODEOWNERS teams (`@example/payments`, `@example/core`, `@example/sdk-tooling`, `@example/quality`) using hierarchical path evaluation rules.

## Possible Strategies
Evaluate path components in strict order: 
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**)
2. Check for `generated`, `v2`, or `models` directories at any depth (conditions **c**, **d**, **e**)
3. Check if path starts with `sdk/tests/` and ends with `.py` (conditions **b** and **f**)
4. Default to `@example/core`

## Retrieved Lessons
- **CO-co06-h01**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` are unambiguously assigned to `@example/payments` regardless of deeper components like `v2` or `generated`.
- **hierarchical-path-evaluation**: Condition **a** (payments module) takes precedence over all other conditions. Only evaluate deeper conditions if **a** is false.
- **CO-co06-h14**: While `v2`/`models` can override **a** in some cases, this requires explicit evidence not present in current observations.

## Execution Checklist
1. **Check condition a**:
   - Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If YES → Assign `@example/payments` immediately
   - If NO → Proceed to next condition

2. **Check for generated/v2/models**:
   - Does any directory component equal `generated`, `v2`, or `models`?
   - If YES → Assign `@example/sdk-tooling` (per CO-co06-h02)
   - If NO → Proceed to next condition

3. **Check condition b + f**:
   - Does path start with `sdk/tests/` AND end with `.py`?
   - If YES → Assign `@example/core` (per CO-co06-h19)
   - If NO → Proceed to default

4. **Default**:
   - Assign `@example/core`

## Cautions
- Never override condition **a** (payments module) without explicit evidence from historical feedback
- Generated directories at any depth trigger `@example/sdk-tooling` only when **a** is false
- File content/business purpose should not influence team assignment
- `v2`/`models` directories may require special handling in some contexts (CO-co06-h14), but current evidence does not support overriding **a**

Current observations and environment feedback always override this skill.