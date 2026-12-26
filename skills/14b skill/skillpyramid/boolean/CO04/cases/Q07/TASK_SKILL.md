# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Code-ownership-assignment based on file path analysis using predefined conditions

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) to map to team labels, defaulting to core if no conditions match

## Retrieved Lessons
- CO-co04-h10: Focus on directory patterns like generated/models/v2
- CO-co04-h03: Recognize dispatch.py in orders/v2 as non-payments
- CO-co04-h17: Map generated/models directories to sdk-tooling

## Execution Checklist
1. Split path into components: `sdk/src/orders/v2/generated/models/dispatch.py`
2. Check condition a: Directory after `sdk/src/` is `orders` (❌ not payments)
3. Check condition b: Path starts with `sdk/tests/` (❌ starts with `sdk/src/`)
4. Check conditions c/d/e: Path contains `v2`, `generated`, and `models` directories (✅ true)
5. Assign label: `@example/sdk-tooling` based on presence of generated/v2/models directories

## Cautions
- Avoid assuming filename relevance beyond .py extension
- Do not consider later 'payments' directories in path
- Ensure condition evaluation order is strictly maintained (a → b → c/d/e → default)

Current observations and environment feedback always override this skill.