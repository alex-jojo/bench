# Hierarchical Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign files to teams based on a layered decision tree of path conditions, where higher-priority rules override lower ones.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) and default, using directory structure and file extensions to determine team ownership.

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Provides structure for evaluating path-based conditions.
- **CO-co08-h11**: Maps codec-related files in orders/v1 to teams.
- **CO-co08-h10**: Handles custom SDK paths with v1 components.
- **payments-module-generated-models-to-quality**: Assigns specific model directories to quality team.

## Execution Checklist
1. **Check for immediate `payments` directory** after `sdk/src/` or `sdk/tests/` (highest priority):
   - If true, assign to `@example/payments`.
2. **If not**, check if path starts with `sdk/tests/`:
   - If true, evaluate nested conditions:
     - `generated`, `models`, or `v2` directories → `@example/quality` or `@example/sdk-tooling` (depending on file type).
     - `.py` files in `generated`/`models` → `@example/sdk-tooling`.
3. **If not**, check for `generated`, `models`, or `v2` directories at any depth:
   - `.py` files → `@example/sdk-tooling`.
   - Non-`.py` files → `@example/core` or `@example/quality` (depending on context).
4. **Default to `@example/core`** for unclassified cases.

## Cautions
- Avoid assuming `.py` files always go to `@example/sdk-tooling` unless in `generated`/`models` contexts.
- `sdk/tests/` paths with `payments` override other conditions.
- Default to `@example/core` only when no specific rules apply.

Current observations and environment feedback always override this skill.