# Hierarchical Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate file paths using a structured condition hierarchy to assign ownership to the correct team, prioritizing specific directory patterns and file types.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, and generated-based) to select the most specific team ownership rule.

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Provides the framework for ordered condition evaluation.
- **CO-co07-h18**: Highlights test files and generated directories as key indicators for core team assignment.
- **CO-co07-h12**: Emphasizes generated directories and `.py` files for core team assignment.
- **CO-co07-h02**: Suggests test paths default to `@example/quality` unless overridden by deeper conditions.
- **CO-co07-h08**: Conflicts by suggesting test paths with `generated`/`models` map to `@example/payments` but is likely outdated.

## Execution Checklist
1. **Check for Payments Module (Condition a)**:  
   - If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.  
   - Example: `sdk/tests/payments/v2/...` → `@example/payments`.

2. **Evaluate Test-Specific Directories (Condition b)**:  
   - If the path starts with `sdk/tests/` and contains `generated`, `v2`, or `models` (at any depth), assign to `@example/core`.  
   - Example: `sdk/tests/orders/v1/generated/...` → `@example/core`.

3. **Check for Generated/Models + `.py` (Condition c/d/e + f)**:  
   - If the path contains `generated`, `v2`, or `models` **and** ends with `.py`, assign to `@example/core`.  
   - Example: `sdk/src/core/models/user.py` → `@example/core`.

4. **Default Fallback**:  
   - If none of the above apply, assign to `@example/core` for unclassified files or `@example/quality` for test files without deeper conditions.

## Cautions
- **Condition Order is Critical**: Lower-level conditions (e.g., `generated`/`models`) must never override higher-priority conditions (e.g., `payments` module).
- **Test Path Conflicts**: Conflicting historical data (e.g., `@example/payments` vs. `@example/core` for `sdk/tests/` paths with `generated`) suggests relying on the latest rule: `generated`/`models` in test paths map to `@example/core`.
- **Edge Cases**: Nested directories (e.g., `sdk/tests/payments/v2/...`) still fall under `@example/payments` if condition a is met.

Current observations and environment feedback always override this skill.