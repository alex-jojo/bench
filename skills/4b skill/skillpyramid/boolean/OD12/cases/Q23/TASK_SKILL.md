# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate order attributes to determine the applicable promotion according to condition prioritization.

## Possible Strategies
1. Check if the customer is a first-order (a) and a member (b) → "Double points"
2. If not, check if the customer is a member (b) or includes a store-brand item (e) → "CNY 20 off"
3. If not, check if the subtotal is ≥200 (d) or ordered on Saturday/Sunday (f) → "Free shipping"
4. Default to "No promotion" if none of the conditions apply

## Retrieved Lessons
- When a and b are true, "Double points" applies (OD-od12-h17)
- When b or e are true, "CNY 20 off" applies (OD-od12-h07)
- When d or f are true, "Free shipping" applies (OD-od12-h13)

## Execution Checklist
- Check if a (first order) and b (member) are true → "Double points"
- Else check if b (member) or e (store-brand item) are true → "CNY 20 off"
- Else check if d (subtotal ≥200) or f (Saturday/Sunday) are true → "Free shipping"
- Else apply "No promotion"

## Cautions
- Strictly follow condition order; earlier conditions override later ones
- Ensure all facts are evaluated as per the problem's six unique attributes
- Current observations and environment feedback always override this skill