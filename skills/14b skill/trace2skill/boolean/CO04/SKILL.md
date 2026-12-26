# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the file path into components using '/' as the delimiter.
2. Check condition a first: If the directory immediately after 'sdk/src/' or 'sdk/tests/' is exactly 'payments', assign to @example/payments.
3. If condition a is false, check condition b: Does the path start with 'sdk/tests/'? If true, assign to @example/quality.
4. If conditions a/b are false, check condition c/d/e: Does any directory component match 'generated', 'v2', or 'models' at any depth? If true, assign to @example/sdk-tooling.
5. If none apply, use the default team (@example/core).
6. Always prioritize condition a over all other conditions regardless of other path components.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition-to-Team Mapping
- Condition a (`sdk/src/payments/` or `sdk/tests/payments/`) → @example/payments
- Condition b (`sdk/tests/` prefix) → @example/quality
- Condition c/d/e (any `generated`, `v2`, or `models` directory component) → @example/sdk-tooling
- Default (none matched) → @example/core

### Evaluation Order
1. Check condition a first (payments directory)
2. If false, check condition b (tests prefix)
3. If false, check condition c/d/e (generated/v2/models directories)
4. If all false, use default (@example/core)

### Critical Failure Patterns
- Agents ignored condition a when 'payments' appears immediately after 'sdk/src/'
- Example: 'sdk/src/payments/v1/...' → @example/payments (not @example/core)
- Example: 'sdk/tests/other/...' → @example/quality
- Example: 'generated/models/...' → @example/sdk-tooling

### Success Examples
- `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` matches condition a → @example/payments (validated in H15)
- `sdk/tests/orders/v1/generated/models/dispatch.test.ts` satisfies c/e → @example/sdk-tooling (H06 success)
- `core/utils.py` → @example/core

## References
Consult a linked note when applicable to the current path.

[Condition Evaluation Rules](references/condition-evaluation.md) - Detailed explanation of condition priority and team mapping
[Condition-to-Team Mapping](references/condition-team-mapping.md) - Explicit mapping of path conditions to ownership teams


## File references/condition-evaluation.md

---
name: condition-evaluation
description: Strict order for path condition evaluation
---

## Condition Evaluation Order

1. **Check for `payments` directory** immediately after `sdk/src/` or `sdk/tests/` (condition a).  
   - Example: `sdk/src/payments/` → `@example/payments`  
   - Ignore later `payments` directories or file content.

2. **Check if path starts with `sdk/tests/`** (condition b).  
   - Example: `sdk/tests/` → `@example/quality`  

3. **Check for `generated`, `v2`, or `models` directories** at any depth (conditions c/d/e).  
   - Example: `sdk/src/generated/models/file.py` → `@example/sdk-tooling` if `.py` (condition f).  

4. **Default to `@example/core`** if no conditions match.

## File references/condition-team-mapping.md

# Condition-to-Team Mapping

**Condition a** (payments directory immediately after sdk/src/ or sdk/tests/) → `@example/payments`
**Condition b** (path starts with sdk/tests/) → `@example/quality`
**Condition c/d/e** (generated/v2/models present at any depth) → `@example/sdk-tooling`
**Default** → `@example/core`

