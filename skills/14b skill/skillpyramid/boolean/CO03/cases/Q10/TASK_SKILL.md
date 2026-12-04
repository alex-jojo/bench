# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file paths to the correct team based on the repository's CODEOWNERS policy using a structured evaluation of path components.

## Possible Strategies
Evaluate file paths against conditions a (immediate payments directory), b (sdk/tests/ prefix), and override rules for generated/v2/models directories, following the prioritization in the ordered-path-evaluation framework.

## Retrieved Lessons
- **ordered-path-evaluation**: Systematically apply conditions a through f in sequence to determine team ownership.
- **CO-co03-h05**: Override rule for paths containing `generated`, `v2`, or `models` at any depth, assigning them to `@example/sdk-tooling` even if they match earlier conditions.
- **CO-co03-h08**: Immediate `payments` directory after `sdk/src/` or `sdk/tests/` determines `@example/payments` ownership.

## Execution Checklist
1. **Check condition a**: Does the directory immediately after `sdk/src/` or `sdk/tests/` equal `payments`? If yes, assign to `@example/payments`.
2. **Check for override conditions**: Does the path contain `generated`, `v2`, or `models` at any depth? If yes, assign to `@example/sdk-tooling` regardless of earlier conditions.
3. **Check condition b**: Does the path start with `sdk/tests/`? If yes, assign to `@example/quality`.
4. **Check condition f**: Does the filename end with `.py`? If yes, assign to `@example/sdk-tooling`.
5. **Default**: If none of the above conditions apply, assign to `@example/core`.

## Cautions
- Condition order is critical: override rules for `generated`, `v2`, and `models` must take precedence over earlier conditions.
- The presence of `v2` or `models` directories in the path overrides `@example/quality` assignment.
- Ensure that the evaluation sequence respects the hierarchy: override conditions first, then condition a, then condition b, and finally condition f.

Current observations and environment feedback always override this skill.