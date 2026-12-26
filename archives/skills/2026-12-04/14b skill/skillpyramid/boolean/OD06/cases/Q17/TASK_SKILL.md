# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion applied based on a structured evaluation of conditions using the six defined facts (a-f) and a priority hierarchy of three conditions.

## Possible Strategies
Evaluate conditions in priority order using the shared framework, checking for the first true condition among:
1. b AND f (Member + weekend order) → "Free shipping"
2. d AND e (Subtotal ≥ CNY 200 + store-brand item) → "CNY 20 off"
3. a AND c (First order + app placement) → "Double points"

## Retrieved Lessons
- OD-od06-h05: Free shipping for Member + weekend orders takes priority over other conditions
- OD-od06-h12: Free shipping for subtotal ≥ CNY 200 and store-brand item is a common condition
- od-od06-h16: Free shipping for store-brand item + weekend order is another valid condition

## Execution Checklist
1. Verify the six facts:
   - a = false (prior orders = 2)
   - b = true (Member)
   - c = true (App placement)
   - d = true (Subtotal ≥ CNY 200)
   - e = true (Store-brand item)
   - f = true (Saturday order)

2. Evaluate conditions in priority order:
   - Condition 1: b AND f → true (Member + weekend) → "Free shipping"
   - If condition 1 is true, select "Free shipping"
   - If condition 1 is false, check condition 2: d AND e → true (Subtotal ≥ CNY 200 + store-brand item) → "CNY 20 off"
   - If condition 2 is false, check condition 3: a AND c → false (not first order) → proceed to default
   - Default: "No promotion" if all conditions fail

## Cautions
- Always follow the priority order of conditions as defined in the task structure
- Ensure each fact is used exactly once across the three conditions
- Do not assume condition priorities beyond what is explicitly defined in the task
- Verify that the selected promotion aligns with the first true condition in the hierarchy

Current observations and environment feedback always override this skill.