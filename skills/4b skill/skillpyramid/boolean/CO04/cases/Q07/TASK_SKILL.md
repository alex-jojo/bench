# CODEOWNERS PATH ANALYSIS

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path based on repository-specific CODEOWNERS rules, prioritizing condition checks in a predefined order.

## Possible Strategies
Evaluate the file path against conditions a, b, c, d, e in sequence. If none apply, default to "core". Use directory components and filename endings to determine ownership.

## Retrieved Lessons
- **CO-co04-h17**: If a file path contains a `generated` directory component, the team is `@example/sdk-tooling`.
- **CO-co04-h08**: If the path starts with `sdk/tests/`, the team is `@example/quality`.
- **CO-co04-h07**: Files in `generated` directories are classified under the `quality` team, overriding `payments` directory rules.

## Execution Checklist
1. **Split the path into components**: `["sdk", "src", "orders", "v2", "generated", "models", "dispatch.py"]`
2. **Check condition a (payments directory)**: The directory immediately after `sdk/src/` is `orders`, not `payments` → **false**.
3. **Check condition b (sdk/tests/)**: The path starts with `sdk/src/` → **false**.
4. **Check condition c (generated directory)**: The path contains a `generated` directory component → **true**. Assign team `@example/sdk-tooling`.
5. **Check condition d (v2 directory)**: The path contains `v2` → **true**, but condition c already applies → **no change**.
6. **Check condition e (models directory)**: The path contains `models` → **true**, but condition c already applies → **no change**.
7. **Check condition f (filename ends with .py)**: The filename ends with `.py` → **true**, but condition c already applies → **no change**.

## Cautions
- Conditions must be checked in strict order. `generated` directories take precedence over `payments` directories.
- Filename endings only apply if no directory conditions are met.
- Always prioritize `sdk/tests/` (condition b) over other conditions.
Current observations and environment feedback always override this skill.