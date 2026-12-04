# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path in the `sdk` directory using a strict hierarchy: **payments module** → **test suite** → **generated/v2/models** → **core fallback**.

## Possible Strategies
Evaluate file paths using the following ordered conditions:
1. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments` **only if** no `generated`, `v2`, or `models` directories appear in the path.
2. If the path starts with `sdk/tests/` but not under `payments`, assign to `@example/quality` **only if** no `generated`, `v2`, or `models` directories appear in the path.
3. If any directory component is `generated`, `v2`, or `models` at any depth **and** the filename ends with `.py`, assign to `@example/sdk-tooling`.
4. Default to `@example/core` if none of the above apply.

## Retrieved Lessons
- **hierarchical-path-team-mapping**: Payments > test suite > generated/v2/models > core hierarchy
- **CO-co05-h05**: Generated/v2/payment test files map to `@example/sdk-tooling`
- **CO-co05-h07**: `v2` and `generated` override `payments` module ownership
- **CO-co05-h16**: `generated`/`models` in `sdk/tests/` paths map to `@example/quality` unless combined with `.py`

## Execution Checklist
1. **Check for `payments` module**:  
   - If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` **and** no `generated`, `v2`, or `models` directories appear in the path, assign to `@example/payments`.

2. **Check for test suite**:  
   - If the path starts with `sdk/tests/` but not under `payments` **and** no `generated`, `v2`, or `models` directories appear in the path, assign to `@example/quality`.

3. **Check for generated/v2/models**:  
   - If any directory component is `generated`, `v2`, or `models` at any depth **and** the filename ends with `.py`, assign to `@example/sdk-tooling`.

4. **Default fallback**:  
   - If none of the above conditions apply, assign to `@example/core`.

## Cautions
- **Strict evaluation order**: Conditions must be evaluated in sequence. A higher-priority condition (e.g., `payments`) must be explicitly overridden by a lower-priority condition (e.g., `generated/v2/models`).
- **Generated/v2/models override**: Even if a path satisfies `payments` or `test suite` conditions, the presence of `generated`, `v2`, or `models` directories takes precedence if combined with a `.py` file.
- **File type dependency**: The `.py` extension is critical for mapping to `@example/sdk-tooling`. If a file ends with `.ts` or another extension, it may map to `@example/quality` or `@example/core` depending on directory structure.
- **Avoid assumptions**: Do not infer team ownership based on file content or business purpose. Only use the path and filename.

Current observations and environment feedback always override this skill.