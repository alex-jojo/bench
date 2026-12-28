# Determine Team for File Paths

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team label based on file path structure using prioritized condition checks.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` (condition a) → team @example/payments
2. If not, check if the path starts with `sdk/tests/` (condition b) → team @example/payments
3. If not, check for `generated` directory (condition c) → team @example/sdk-tooling
4. If not, check for `v2` directory (condition d) → team @example/core
5. If not, check for `models` directory (condition e) → team @example/core
6. Default to @example/core if none apply

## Retrieved Lessons
- Condition a takes precedence over all others (CO-co11-h19)
- File paths in `sdk/src/payments/` always map to @example/payments (CO-co11-h19)
- `v2` and `models` directories in `sdk/src/` map to core (CO-co11-h20)
- `generated` directories in `sdk/src/` map to sdk-tooling (CO-co11-h19)

## Execution Checklist
- Check if path starts with `sdk/src/payments/` → if yes, return @example/payments
- Check if path starts with `sdk/tests/` → if yes, return @example/payments
- Check if any directory component is `generated` → if yes, return @example/sdk-tooling
- Check if any directory component is `v2` → if yes, return @example/core
- Check if any directory component is `models` → if yes, return @example/core
- Default to @example/core if none of the above apply

## Cautions
- Conditions must be checked in strict order (a → b → c → d → e)
- Avoid overlapping matches between condition a/b and c/d/e
- The filename ending in `.py` does not affect team determination
- The `v1` directory in this path does not trigger any condition