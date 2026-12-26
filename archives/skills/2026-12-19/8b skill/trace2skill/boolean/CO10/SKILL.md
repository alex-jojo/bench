# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

Evaluate conditions in this strict order: a → b → (c OR d OR e) → f. Condition a (payments directory) always takes precedence over tests directories or other markers. Default to @example/core for .py files if all conditions fail.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition-to-Team Mapping
- (a) sdk/src/payments/ or sdk/tests/payments/: @example/payments
- (b) sdk/tests/: @example/quality
- (c/d/e) generated/v2/models directory: @example/sdk-tooling
- (f) .py filename: @example/core (fallback after a-b-c/d/e)

### Critical Example
Path: sdk/src/payments/v2/generated/models/refund.py
- Condition a applies: payments is the immediate directory after sdk/src/
- Team: @example/payments (priority over other conditions)

### Filename Priority
When both directory conditions (a/b) and filename condition (f) are true, prioritize filename-based rules. Example: sdk/tests/payments/file.py selects @example/payments over @example/quality.

### Directory Validation
Split paths into components and verify each level explicitly. For paths starting with sdk/tests/, check if the next component is payments. For other paths, search for payments directory at the correct level. Prioritize checking for generated directories (condition c) early to ensure correct routing to tooling teams.

## References
- [Condition Evaluation Order](references/condition-order.md): Detailed workflow for prioritizing path classification rules
- [Directory Parsing Guide](references/directory-parsing.md): How to validate directory hierarchies in paths
- [Filename Priority](references/filename-priority.md): When both directory and filename conditions apply, prioritize filename-based rules


## File references/condition-order.md

## Condition Evaluation Order
Conditions must be checked in this strict sequence:
1. **Condition a** (payments directory immediately after sdk/src/ or sdk/tests/)
2. **Condition b** (path starts with sdk/tests/)
3. **Conditions c/d/e** (generated/v2/models directories at any depth)
4. **Condition f** (filename ends with .py)

Always validate the full directory hierarchy before applying any condition.

## File references/directory-parsing.md

## Directory Parsing Guide
1. Split the path into components using `/` as delimiter
2. Identify the directory immediately after `sdk/src/` or `sdk/tests/`
3. For paths starting with `sdk/tests/`, check if the next component is `payments`
4. For other paths, search for `payments` directory at the correct level
5. Verify that `generated`, `v2`, or `models` directories exist at any depth

## File references/filename-priority.md

## Filename Priority
When both directory conditions (a/b) and filename condition (f) are true, prioritize filename-based rules. Example: sdk/tests/payments/file.py selects @example/payments over @example/quality.

