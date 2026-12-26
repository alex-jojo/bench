# Team Assignment from Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on a priority list of directory and filename conditions.

## Possible Strategies
1. Split the file path into components using `/` as the delimiter
2. Check conditions in sequence: 
   - a: Path starts with `sdk/src/payments/` or `sdk/tests/payments/`
   - b: Path starts with `sdk/tests/` but not `sdk/tests/payments/`
   - c/d/e: Any directory component is `generated`, `v2`, or `models`
   - f: Filename ends with `.py`
3. Map the first true condition to the corresponding team

## Retrieved Lessons
- Use hierarchical priority of path conditions to determine ownership
- Conditions are evaluated in strict order (a → b → c → d → e → f)
- Filename extensions only matter for condition f
- Overlapping conditions (e.g., `sdk/tests/payments/`) are resolved by the priority order

## Execution Checklist
- Split the path into components: `sdk`, `src`, `payments`, `v1`, `generated`, `codecs`, `refund_codec.ts`
- Check condition a: Path starts with `sdk/src/payments/` → true
- Assign team `@example/payments` (condition a takes priority over subsequent checks)
- Confirm no deeper conditions (c/d/e) override the initial match

## Cautions
- Conditions must be evaluated in strict order
- Deeply nested directories like 'generated' do not override shallow matches
- Filename extensions only matter for condition f
- Current observations and environment feedback always override this skill