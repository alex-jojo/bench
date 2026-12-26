# Codeowners Path Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the CODEOWNERS team for a file path in a monorepo based on directory structure and naming conventions

## Possible Strategies
Evaluate path components against ordered conditions (a, b, and c/d/e group) to determine team ownership using hierarchical directory patterns

## Retrieved Lessons
- From CO-co09-h06: Files containing `generated` directory components are owned by `@example/sdk-tooling`
- From CO-co09-h10: Paths with `generated` or `models` directories override other conditions for `@example/sdk-tooling`
- From CO-co09-h09: Default to `@example/core` if none of a, b, or c/d/e conditions apply

## Execution Checklist
1. Split the path into components: `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts` → `["sdk", "src", "orders", "v2", "custom", "codecs", "dispatch_codec.ts"]`
2. Check condition a: Is the directory immediately after `sdk/src/` exactly `payments`? No, it's `orders`
3. Check condition b: Does the path start with `sdk/tests/`? No, it starts with `sdk/src/`
4. Check condition group c/d/e: Does any directory component equal `generated`, `v2`, or `models`? Yes, `v2` is present
5. Map to team: Based on retrieved skills, `v2` in any directory component maps to `@example/sdk-tooling`

## Cautions
- Avoid assuming team mappings not explicitly defined in the rules
- Do not prioritize filename content over directory structure
- Be cautious with `v2` directory interpretation as it may relate to multiple teams

Current observations and environment feedback always override this skill.