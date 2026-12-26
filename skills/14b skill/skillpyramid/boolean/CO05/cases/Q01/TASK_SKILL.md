# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for files in `sdk/src` or `sdk/tests` based on directory structure, file attributes, and prioritized conditions.

## Possible Strategies
1. **Check for payments directory**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check for test paths**: If the path starts with `sdk/tests/`, consider `@example/quality`.
3. **Check for generated/v2/models directories and .py files**: If any of these directories exist at any depth and the file ends in `.py`, assign to `@example/sdk-tooling`.
4. **Default to core**: If none of the above conditions apply, assign to `@example/core`.

## Retrieved Lessons
- **CO-co05-h18**: Paths with `generated`, `v2`, or `models` directories and `.py` files should use hierarchical path evaluation to determine ownership.
- **CO-co05-h08**: Files like `dispatch_codec.py` in `custom/codecs` directories under `sdk/src` map to `@example/sdk-tooling`.
- **CO-co05-h20**: Paths like `sdk/src/orders/v2/custom/codecs/dispatch_codec.py` indicate `@example/sdk-tooling` ownership due to their structure.

## Execution Checklist
1. **Parse the file path**: Split the path into components to identify directory structure and filename.
2. **Check condition a**: Verify if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`.
3. **Check condition b**: Confirm if the path starts with `sdk/tests/`.
4. **Check condition c/d/e & f**: Determine if any of `generated`, `v2`, or `models` exist at any depth and if the filename ends with `.py`.
5. **Assign team label**: 
   - If condition a is true, use `@example/payments`.
   - If condition b is true, use `@example/quality`.
   - If condition c/d/e & f is true, use `@example/sdk-tooling`.
   - If none apply, use `@example/core`.

## Cautions
- Avoid assuming ownership based on file content rather than path structure.
- Ensure `v2` is not nested within `payments` directories, as this would override the condition.
- Verify that `.py` extension is checked after directory pattern matching to avoid misclassification.

Current observations and environment feedback always override this skill.