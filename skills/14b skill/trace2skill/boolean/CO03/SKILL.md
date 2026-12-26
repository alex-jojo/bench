# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path on '/' and identify the filename
2. Check condition a first: If the directory immediately after 'sdk/src/' or 'sdk/tests/' is exactly 'payments', assign @example/payments and stop further checks
3. If condition a is false, check condition b: If the path starts with 'sdk/tests/', assign @example/quality
4. If neither a nor b applies, check for any occurrence of 'generated', 'v2', or 'models' directories at any depth (conditions c/d/e). If matched, assign @example/sdk-tooling
5. Default to @example/core if no conditions apply

## Repository Evidence
Use observations from this repository to guide the choice.

- Condition a (immediate 'payments' after sdk/src/ or sdk/tests/) takes absolute precedence. Example: `sdk/src/payments/v2/generated/file.py` → @example/payments
- Condition b (paths starting with sdk/tests/) applies only if a is false. Example: `sdk/tests/utils/file.py` → @example/quality
- Conditions c/d/e (generated/v2/models at any depth) apply only if a/b are false. Example: `sdk/src/core/generated/v2/models/file.py` → @example/sdk-tooling
- .py files only matter when no higher priority condition matches. Example: `models/file.test.ts` fails condition 3 due to .ts extension

### Condition Evaluation Priority
- Always evaluate conditions in this strict order: a → b → c/d/e → default
- Condition a takes precedence over all other conditions. When true, ignore filename content and later directories.
- Condition b (paths starting with `sdk/tests/`) maps to @example/quality unless condition a applies.
- Conditions c/d/e (any depth `generated`, `v2`, or `models`) map to @example/sdk-tooling.
- Default maps to @example/core.

### Critical Evaluation Order Examples
- `sdk/src/payments/v1/generated/file.py` → @example/payments (a overrides c)
- `sdk/tests/payments/models/test.py` → @example/payments (a overrides e)
- `sdk/src/other/models/file.py` → @example/sdk-tooling (e applies)
- `sdk/src/payments/generated/file.py` → @example/payments (a still applies despite c)
- `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` → @example/sdk-tooling (c and d apply)
- `sdk/tests/payments/v2/generated/file.py` → @example/payments (a takes precedence over c)

## References
Consult a linked note when applicable to the current path.

[Classification Edge Cases](references/classification-edge-cases.md) - Examples of condition precedence
[Condition Evaluation Order](references/condition-evaluation.md) - Detailed rules for prioritizing directory checks
[Condition Priority Hierarchy](references/condition-priority.md) - Evaluation order and override rules
[Classification Examples](references/classification-evidence.md) - Team mappings for specific paths


## File references/classification-edge-cases.md

---
name: classification-edge-cases
description: Examples of condition precedence in path evaluation
---

## Condition Precedence Examples

### Correct Application of Condition a
**Path:** `sdk/src/payments/v2/models/file.py`  
**Evaluation:**  
- Condition a is true (directory after `sdk/src/` is `payments`) → **@example/payments**  
- Subsequent directories (`v2`, `models`) are ignored per rules

### Incorrect Application (Avoid This)
**Path:** `sdk/src/payments/generated/file.py`  
**Mistake:** Assuming `generated` overrides condition a  
**Correct Outcome:** Still **@example/payments** as condition a takes precedence

### Condition b Example
**Path:** `sdk/tests/utils/file.py`  
**Evaluation:**  
- Condition a is false (directory after `sdk/tests/` is `utils`)  
- Condition b is true (`sdk/tests/` prefix) → **@example/quality**

### Generated/v2/models Combination
**Path:** `sdk/src/core/generated/v2/models/file.py`  
**Evaluation:**  
- Condition a is false (directory after `sdk/src/` is `core`)  
- Condition c (generated), d (v2), e (models) all true → **@example/sdk-tooling**

## File references/classification-evidence.md

---
name: classification-evidence
description: Team mappings for specific path examples
---

## Classification Examples

- **@example/payments**: `sdk/src/payments/v1/models/test_payment.py` (condition a)
- **@example/quality**: `sdk/tests/payments/validation_test.py` (condition b)
- **@example/sdk-tooling**: `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` (conditions c and d)
- **@example/core**: `sdk/src/other_module/file.txt` (default)
- **@example/payments**: `sdk/tests/payments/v2/generated/file.py` (condition a overrides c)
- **@example/sdk-tooling**: `sdk/src/core/generated/v2/models/file.py` (conditions c/d/e)

## File references/condition-evaluation.md

---
name: condition-evaluation
description: Detailed rules for evaluating path conditions in order of precedence
---

## Evaluation Order

1. **Check for condition a** first:  
   - Look for 'payments' immediately after `sdk/src/` or `sdk/tests/`
   - Example: `sdk/src/payments/api/v2/models/file.py` satisfies condition a

2. **Check for condition b** next:  
   - Paths starting with `sdk/tests/`
   - Example: `sdk/tests/v2/api/file.py` satisfies condition b

3. **Check for generated/v2/models directories** (conditions c/d/e) if a/b are false:
   - Look for any occurrence of 'generated', 'v2', or 'models' in the path at any depth
   - Example: `sdk/src/core/generated/v2/models/file.py` satisfies conditions c/d/e

4. **Default to @example/core** if none of the above apply

## File references/condition-priority.md

---
name: condition-priority
description: Evaluation order and override rules for path conditions
---

## Condition Evaluation Hierarchy

Always evaluate conditions in this strict order:
1. **Condition a** (immediate 'payments' directory after 'sdk/src/' or 'sdk/tests/')
2. **Condition b** (path starts with 'sdk/tests/')
3. **Conditions c/d/e** (any depth 'generated', 'v2', or 'models' directories)

Example: 'sdk/src/payments/...' always maps to @example/payments regardless of later directories. 'sdk/tests/...' maps to @example/quality unless condition a applies.

