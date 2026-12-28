# Determine Team for File Paths

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file path by evaluating it against predefined conditions in order.

## Possible Strategies
1. Check if the path meets condition a (payments directory) by looking for "payments" immediately after "sdk/src/" or "sdk/tests/".
2. If not, check condition b (path starts with "sdk/tests/").
3. If not, check condition e (directory contains "models").
4. If none apply, use the default team.

## Retrieved Lessons
- CO-co11-h11: Delegates test file path evaluation to a standardized skill.
- CO-co11-h20: Uses ordered conditions to determine team based on directory structure.
- CO-co11-h08: Evaluates conditions in priority order (a → b → c → d → e).

## Execution Checklist
- Split the path into components: `sdk/src/orders/v1/custom/models/dispatch.ts`
- Check condition a: Directory after `sdk/src/` is `orders` → not `payments` → false
- Check condition b: Path starts with `sdk/tests/` → false
- Check condition e: Directory contains `models` → true (last component is `models`) → use `@example/core`

## Cautions
- Ensure conditions are checked in order (a → b → c → d → e).
- Verify directory components at all depths, not just immediate parents.
- The team label must be one of the allowed options: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`.

Current observations and environment feedback always override this skill.