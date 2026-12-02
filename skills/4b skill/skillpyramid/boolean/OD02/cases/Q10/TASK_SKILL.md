# Promotion Assignment Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply the first valid promotion based on order conditions evaluated in sequence, with "No promotion" as the default when no conditions are met.

## Possible Strategies
1. Check if the order was placed on a weekend (Saturday/Sunday) and includes a store-brand item.  
2. If not, check if the order was placed via the app and includes a store-brand item.  
3. If not, check if the merchandise subtotal meets the CNY 200 threshold.  
4. If none of the conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od02-h11**: "Double points" applies when order includes a store-brand item and was placed on a weekend.  
- **OD-od02-h12**: "Free shipping" applies when order is placed via the app and includes a store-brand item.  
- **OD-od02-h10**: "CNY 20 off" applies when merchandise subtotal meets CNY 200 threshold.  

## Execution Checklist
- **Check condition 1**: Is the order placed on a weekend (Saturday/Sunday) **and** includes a store-brand item?  
  - Yes → Apply **"Double points"**.  
  - No → Proceed to condition 2.  
- **Check condition 2**: Is the order placed via the app **and** includes a store-brand item?  
  - Yes → Apply **"Free shipping"**.  
  - No → Proceed to condition 3.  
- **Check condition 3**: Is the merchandise subtotal ≥ CNY 200?  
  - Yes → Apply **"CNY 20 off"**.  
  - No → Apply **"No promotion"**.  

## Cautions
- Conditions must be evaluated in strict order (1 → 2 → 3).  
- Each fact (a-f) is used exactly once across conditions.  
- Environment feedback (e.g., incorrect label feedback) overrides all logic.  
- Ensure the order facts match the evaluated conditions.  
- "No promotion" applies only when all conditions are false.