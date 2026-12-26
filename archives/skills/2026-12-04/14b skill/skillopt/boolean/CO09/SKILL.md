

## Routing Condition-to-Label Mapping
Evaluate conditions in this order:
1. **If condition a is true** (directory after `sdk/src/` or `sdk/tests/` is exactly `payments`): assign `@example/payments`
2. **If condition b is true** (path starts with `sdk/tests/`): assign `@example/sdk-tooling`
3. **If any of c, d, or e is true** (any depth contains `generated`, `v2`, or `models`) **AND** **f is true** (file ends with `.py`): assign `@example/core`
4. **Default** (if none of the above): assign `@example/quality`

## Evaluation Priority
Conditions must be evaluated in strict order (a → b → c → d → e → f). If multiple conditions are true, only the first one in this sequence determines the label.

## Special Case Rules
- For paths starting with `sdk/tests/`, ignore any subsequent `payments` directories
- When evaluating generated/models/v2 directories, check all depth levels, not just immediate parent
