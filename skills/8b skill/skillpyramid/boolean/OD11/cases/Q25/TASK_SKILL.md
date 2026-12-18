# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct promotion based on sequential evaluation of order conditions, prioritizing the first true condition.

## Possible Strategies
1. Evaluate conditions in sequence: first order (a), member/app (b/c), and subtotal/store-brand (d/e)
2. Apply "CNY 20 off" if app (c) or subtotal ≥200 (d) is the first true condition
3. Use "Free shipping" for store-brand items (e) on weekends (f)
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- Use sequential condition evaluation with all six facts (a-f) exactly once across three conditions
- Prioritize "CNY 20 off" for app (c) or subtotal ≥200 (d) as first true condition
- Apply "Free shipping" for store-brand items (e) on weekends (f)
- Default to "No promotion" when all conditions are false

## Execution Checklist
1. Check if order is first (a): false (prior orders = 2)
2. Check if member (b) and app (c): false (regular customer + website)
3. Check if subtotal ≥200 (d) or store-brand (e): true (218 CNY subtotal + store-brand item)
4. Apply "CNY 20 off" for subtotal ≥200 (d) as first true condition
5. Confirm no conflicting feedback rules apply

## Cautions
- Conditions are evaluated in fixed order: a → b/c → d/e
- Ensure correct mapping of facts to conditions
- Feedback handling must preserve original condition evaluation order
- "CNY 20 off" takes precedence over other promotions when applicable

Current observations and environment feedback always override this skill.