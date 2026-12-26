# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for files in `sdk/src` or `sdk/tests` using hierarchical path evaluation rules that prioritize payments directories, then generated/v2/models directories with `.py` files.

## Possible Strategies
Evaluate path components in strict priority order: 
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if path starts with `sdk/tests/` (condition b)
3. Check if any directory component is `generated`, `v2`, or `models` AND filename ends with `.py` (condition c/d/e + f)

## Retrieved Lessons
- **CO-co05-h18**: Delegates generated/v2/models + .py files to hierarchical path evaluation framework
- **CO-co05-h13**: Assigns generated/v2/models directories to `@example/sdk-tooling` when no higher-priority conditions apply
- **CO-co05-h08**: Validates hierarchical evaluation workflow for test files and Python files in tooling directories

## Execution Checklist
1. Split path into components: `sdk/src/orders/v2/generated/models/dispatch.py` → ['sdk', 'src', 'orders', 'v2', 'generated', 'models', 'dispatch.py']
2. Check condition a: Is directory after `sdk/src/` exactly `payments`? → `orders` ≠ `payments` → ❌
3. Check condition b: Does path start with `sdk/tests/`? → Starts with `sdk/src/` → ❌
4. Check condition c/d/e + f: 
   - Any directory component is `generated`, `v2`, or `models`? → `v2`, `generated`, `models` all present ✅
   - Filename ends with `.py`? → `dispatch.py` ✅
5. Map to team label: 
   - Condition a (payments) is false
   - Condition b (tests) is false
   - Condition c/d/e + f is true → Assign to `@example/sdk-tooling`

## Cautions
- Strictly follow evaluation order: a → b → (c/d/e + f)
- Default to `@example/core` only if all conditions fail
- Do not override hierarchical evaluation framework rules
- Ensure generated/v2/models directories are checked at any depth in the path

Current observations and environment feedback always override this skill.