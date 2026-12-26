# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path based on CODEOWNERS rules using directory structure analysis.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c) to determine team ownership using directory structure and file metadata. Prioritize conditions in the order: (a) payments module detection, (b) test path detection, (c) presence of generated/v2/models directories.

## Retrieved Lessons
- **CO-co12-h05** establishes that paths starting with `sdk/src/payments/` and containing `generated`, `v2`, or `models` directories map to `@example/core`.
- **CO-co12-h08** confirms that `generated`, `v2`, or `models` directories in `sdk/tests/` paths map to `@example/core`.
- **CO-co12-h17** shows that `models` directories override `payments` directory condition when both are present.
- **CO-co12-h06** indicates that `.py` files in `sdk/src/payments/` map to `@example/quality`, but this does not apply to `.ts` files.

## Execution Checklist
1. Split the path on `/` and identify the directory components.
2. Check if condition a is true: the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
3. If condition a is true, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c, d, or e).
4. If any of these directories are present, assign to `@example/core`.
5. If condition a is true but none of c/d/e are present, assign to `@example/payments`.
6. If condition b is true (path starts with `sdk/tests/`), check for presence of `generated`, `v2`, or `models` directories. If present, assign to `@example/core`; otherwise, assign to `@example/sdk-tooling`.
7. If none of the conditions apply, default to `@example/quality`.

## Cautions
- Strictly follow condition evaluation order: a → b → c/d/e.
- Generated directories at any depth trigger condition c.
- File extensions (like `.ts`) do not affect condition evaluation.
- The presence of `generated`, `v2`, or `models` directories overrides the `payments` module condition (a) when both are true.
- Default to `@example/quality` only when all conditions fail.

Current observations and environment feedback always override this skill.