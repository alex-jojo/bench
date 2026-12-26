# Promotion Eligibility Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility for an order based on six facts (a-f) and three ordered conditions, selecting the first matching promotion or defaulting to "No promotion"

## Possible Strategies
1. Check conditions in strict order: 
   - Condition 1: App placement (c) AND subtotal ≥ CNY 200 (d)
   - Condition 2: Store-brand item (e) AND weekend placement (f)
   - Condition 3: Member status (b) OR first-time order (a)
2. Use shared skill to validate subtotal ≥ CNY 200
3. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- **OD-od11-h16**: Confirms need to check app placement (c) and subtotal (d) first for CNY 20 off promotion
- **check-merchandise-subtotal-for-cny20-off**: Must validate subtotal ≥ CNY 200 using shared skill
- **OD-od11-h15**: Ensures store-brand item (e) is checked as part of second condition

## Execution Checklist
1. [Check condition 1: (c AND d)] 
   - Use shared skill to verify subtotal ≥ CNY 200
   - If true, apply "CNY 20 off" promotion
2. [Check condition 2: (e AND f)]
   - If true, apply "Free shipping" promotion
3. [Check condition 3: (b OR a)]
   - If true, apply "Double points" promotion
4. If all conditions false, apply "No promotion"

## Cautions
- Condition order is critical - must evaluate in sequence (1 → 2 → 3)
- "Regular customer" explicitly negates membership-based promotions
- Each fact (a-f) must be used exactly once across conditions
- Subtotal validation must use shared skill for consistency

Current observations and environment feedback always override this skill.