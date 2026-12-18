# Evaluate Store Promotion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating order facts against condition rules in sequence, applying the first true condition. If all conditions fail, use the default promotion.

## Possible Strategies
1. Check if the order meets the "Double points" criteria via shared condition evaluation
2. Verify store-brand (e) or subtotal (d) conditions for promotions
3. Confirm weekend (f) eligibility for promotions

## Retrieved Lessons
- Use shared condition evaluation logic for d (subtotal ≥200), e (store-brand), and f (weekend) in that order
- "Double points" applies when store-brand (e) is true and conditions are evaluated sequentially
- "CNY 20 off" applies if subtotal (d) is true
- "Free shipping" applies if weekend (f) is true
- Default to "No promotion" if all conditions fail

## Execution Checklist
1. Check if merchandise subtotal (d) is ≥ CNY 200 → False (86 < 200)
2. Check if order includes store-brand item (e) → True
3. Apply "Double points" promotion based on condition order (e is true)
4. Confirm no conflicting conditions override this result

## Cautions
- Ensure conditions are evaluated in the correct order (d → e → f)
- Verify that all six facts are used exactly once across conditions
- Default to "No promotion" only if all three conditions fail
- The customer's membership status (b) and app placement (c) do not override the condition order evaluation

Current observations and environment feedback always override this skill.