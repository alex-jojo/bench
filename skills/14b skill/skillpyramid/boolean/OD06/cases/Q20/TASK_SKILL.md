# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate ordered logical conditions to select the first applicable promotion from a set of four options, with a fallback to "No promotion" if all conditions fail.

## Possible Strategies
1. Parse order facts into boolean values for a-f
2. Evaluate three pre-defined logical conditions in sequence
3. Select the first applicable promotion from condition-to-label mapping
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- **promotion-condition-evaluation**: Abstract pattern for evaluating ordered logical conditions to select the first applicable promotion with a fallback default.
- **OD-od06-h07**: When order channel is "App" and subtotal ≥ CNY 200, "Free shipping" applies.
- **OD-od06-h13**: When subtotal ≥ CNY 200 and includes store-brand item, "CNY 20 off" applies.
- **OD-od06-h15**: When order placed on weekend, "Free shipping" applies.

## Execution Checklist
1. Check if order was placed on Saturday or Sunday (f):
   - If true → "Free shipping" applies
2. Check if order channel is "App" (c) AND subtotal ≥ CNY 200 (d):
   - If true → "Free shipping" applies
3. Check if membership is "Member" (b) AND includes store-brand item (e):
   - If true → "CNY 20 off" applies
4. If none of the above conditions are true → "No promotion" applies

## Cautions
- The exact order of conditions may vary per store configuration
- Default fallback must be explicitly defined
- Ensure all conditions are evaluated in the correct sequence
- Verify that each fact is used exactly once across conditions

Current observations and environment feedback always override this skill.