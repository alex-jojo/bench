# team-assignment-based-on-directory-structure-and-filename-suffix

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for file paths starting with `sdk/tests/` based on directory structure and filename rules.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, determine team based on directory structure and filename.
2. If not, evaluate generated (c), v2 (d), or models (e) directories, or .py filename (f).

## Retrieved Lessons
- **CO-co06-h04**: Path starting with `sdk/tests/` maps to `@example/quality`.
- **CO-co06-h11**: Paths in `sdk/tests/` are assigned to `@example/quality` unless under `payments/`.
- **CO-co06-h15**: Paths in `sdk/tests/` with `generated/` or `v2/` directories are assigned to `@example/core`.
- **CO-co06-h02**: Use prioritized conditions (a → b → c → d → e → f) for directory and filename rules.

## Execution Checklist
- **Check path starts with `sdk/tests/`**:
  - Path: `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` → **Yes**.
- **Evaluate condition b (path starts with `sdk/tests/`)**:
  - True → Apply team assignment based on directory structure and filename.
- **Check for generated directory**:
  - Path contains `generated/` → **Yes**.
  - Generated directories (c) override other conditions.
- **Determine team**:
  - Path starts with `sdk/tests/` and contains `generated/` → Team is `@example/core`.

## Cautions
- Ambiguities in directory structure may require fallback to default.
- Ensure filename suffix checks are prioritized when applicable.
- Current observations and environment feedback always override this skill.