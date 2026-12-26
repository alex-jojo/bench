# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition a first**: If path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the owning team is always @example/payments. Ignore deeper directories like `v1`, `generated`, or `models` for this condition.
2. **Check condition b next**: If path starts with `sdk/tests/`, map to @example/quality.
3. **Check conditions c/d/e**: If any directory component is `generated`, `v2`, or `models` (at any depth), map to @example/sdk-tooling.
4. **Default to core**: If none apply, default to @example/core.

## Repository Evidence
Use observations from this repository to guide the choice.

### Priority Order
- **Condition a** (payments directory) > **Condition b** (sdk/tests/) > **Conditions c/d/e** (generated/v2/models) > **Default** (core)

### Success Patterns
- Paths starting with `sdk/tests/` unconditionally belong to @example/quality (direct prefix match).
- Paths with `sdk/tests/payments/` indicate payments module tests and should be evaluated before other conditions.
- `generated`, `v2`, or `models` directories override general patterns (e.g., `sdk/src/payments/v2/file.py` uses `v2` before `payments`).
- Ambiguity resolution: When multiple conditions apply, default to @example/core (e.g., `sdk/tests/payments/generated/file.py` selects @example/core over @example/payments).

## References
Consult a linked note when applicable to the current path.


## References

For detailed condition prioritization, see [classification-evidence.md](references/classification-evidence.md).

## File references/classification-evidence.md

### Condition Prioritization
1. **Condition a** always takes precedence for paths starting with `sdk/src/` or `sdk/tests/`.
2. **Condition b** checks if the path starts with `sdk/tests/`.
3. **Conditions c/d/e** evaluate deeper directories (e.g., `generated`, `v2`, `models`) in order.
4. **Default** (core) is used when all prior conditions fail.

