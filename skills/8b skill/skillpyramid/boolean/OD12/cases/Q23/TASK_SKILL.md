# Promotion Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on sequential condition evaluation using the six facts (a-f) and their prioritized order.

## Possible Strategies
1. Evaluate conditions in the order: **b (membership) → f (weekend) → a (first order)** 
2. Check for combinations of facts that trigger specific promotions:
   - **b and f** → "CNY 20 off" (OD-od12-h13)
   - **e and f** → "Free shipping" (OD-od12-h20)
   - **a** → "Double points" (OD-od12-h14)
   - Default → "No promotion"

## Retrieved Lessons
- **OD-od12-h13**: Member (b) + Weekend (f) → "CNY 20 off"
- **OD-od12-h20**: Store-brand (e) + Weekend (f) → "Free shipping"
- **OD-od12-h14**: New customer (a) + Member (b) + Store-brand (e) → "Double points"
- **OD-od12-h07**: Member (b) as fallback → "CNY 20 off"
- **OD-od12-h04**: New member (a and b) → "CNY 20 off"
- **od-od12-h16**: Subtotal (d) as first condition → "CNY 20 off"

## Execution Checklist
1. **Check membership status (b)**: 
   - If true → Evaluate **weekend (f)** next
2. **Check weekend (f)**: 
   - If true → Apply "CNY 20 off"
3. **If membership (b) is true but weekend (f) is false**: 
   - Evaluate **first order (a)** next
4. **If no conditions are met**: 
   - Default to "No promotion"

## Cautions
- Conditions must follow the exact order: **b → f → a**
- Ensure all six facts (a-f) are used exactly once across conditions
- Verify weekend (f) is correctly identified as Saturday
- Avoid overriding promotions from higher-priority conditions (b and f)
- If subtotal (d) or store-brand (e) are true but not prioritized, default to "No promotion"

Current observations and environment feedback always override this skill.