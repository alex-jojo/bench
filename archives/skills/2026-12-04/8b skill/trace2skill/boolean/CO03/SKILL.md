# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition a first**: Verify if the path starts with `sdk/src/` or `sdk/tests/` and the immediate subdirectory is exactly `payments` (condition a). Assign to `@example/payments` if true.
2. **Check condition b**: If condition a fails, check if the path starts with `sdk/tests/` (condition b). Assign to `@example/quality` if true.
3. **Check conditions c/d/e**: If no match, evaluate all directory components for `generated`, `v2`, or `models` at any depth. Assign to `@example/sdk-tooling` if any match.
4. **Default**: Assign to `@example/core` if all conditions fail.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Priority
Evaluate in this order: **a → b → c/d/e → default**. Always check condition a (payments directory) first, even if other conditions like generated/v2 appear earlier in the path.

### Team Mapping
- **a (payments directory)** → `@example/payments`
- **b (tests path)** → `@example/quality`
- **c/d/e (generated/v2/models)** → `@example/sdk-tooling`
- **Default** → `@example/core`

### Examples
- `sdk/src/payments/service.py` → `@example/payments` (condition a)
- `sdk/tests/payments/test_utils.py` → `@example/payments` (condition a)
- `sdk/src/generated/models.py` → `@example/sdk-tooling` (condition c/e)
- `sdk/tests/models/file.py` → `@example/sdk-tooling` (condition e) before `@example/quality` (condition b)

## References
Consult a linked note when applicable to the current path.

- [Condition Evaluation Order](references/condition-evaluation.md)
- [Classification Edge Cases](references/classification-edge-cases.md)
- [Path Parsing Examples](references/path-parsing.md)
- [Condition Prioritization](references/classification-order.md)


## File references/classification-edge-cases.md

## Classification Edge Cases

### Generated Directories
Paths like `sdk/src/payments/generated/models/file.py` satisfy condition c because `generated` appears in the directory hierarchy. Always scan all levels, not just immediate parents.

### Version Directories
`v2` directories (e.g., `sdk/tests/v2/payments/test.py`) trigger condition d and map to `@example/sdk-tooling`.

### Model Directories
`models` directories (e.g., `sdk/src/models/data.py`) satisfy condition e and map to `@example/sdk-tooling`.

## File references/classification-order.md

## Condition Evaluation Order
1. **Condition a first**: Check if the path starts with `sdk/src/` or `sdk/tests/` and the immediate subdirectory is `payments`.
2. **Condition b next**: Check if the path starts with `sdk/tests/` after condition a fails.
3. **Conditions c/d/e**: Evaluate all directory components for `generated`, `v2`, or `models` at any depth.
4. **Default**: Use `@example/core` if no conditions match.

**Example**: `sdk/tests/models/file.py` → `@example/sdk-tooling` (condition e) before `@example/quality` (condition b).

## File references/condition-evaluation.md

## Condition Evaluation Order

### Priority Rules
1. **Condition a** (`payments` directory immediately after `sdk/src/` or `sdk/tests/`) overrides all other conditions
2. **Condition b** (`sdk/tests/` prefix) overrides condition a
3. **Conditions c/d/e** (`generated`, `v2`, or `models` directory anywhere in path) override conditions a/b
4. **Default** applies if no conditions match

### Directory Component Checks
- Split the path into components using `/` as separator
- Check **all** components for matches to c/d/e, not just immediate parents
- Ignore filenames and business purpose when determining module ownership

## File references/path-parsing.md

## Path Parsing Examples

### Example 1: `sdk/src/payments/v2/generated/codecs/refund_codec.py`
- Split path into [`sdk`, `src`, `payments`, `v2`, `generated`, `codecs`, `refund_codec.py`]
- Condition a is satisfied (immediate directory after `sdk/src/` is `payments`)
- Subsequent directories (`v2`, `generated`) do not affect condition a

### Example 2: `sdk/tests/payments/test_utils.py`
- Condition a is satisfied (immediate directory after `sdk/tests/` is `payments`)
- Condition b (path starts with `sdk/tests/`) is also satisfied but condition a takes precedence

