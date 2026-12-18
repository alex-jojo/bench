# Promotion Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on evaluating three ordered conditions using order facts, with a default fallback if no conditions are met.

## Possible Strategies
1. Evaluate conditions in sequence: 
   - **Condition 1**: Check if (a OR b) is true → "Double points"
   - **Condition 2**: Check if (c OR d) is true → "CNY 20 off"
   - **Condition 3**: Check if (e OR f) is true → "Free shipping"
2. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **OD-od03-h04**: Use fact presence/absence to eliminate options (e.g., "Double points" ruled out with certain facts).
- **OD-od03-h18**: Default to "No promotion" when conditions are unmet.
- **Promotion-Evaluation-Workflow**: Conditions are evaluated sequentially with OR logic and a default fallback.

## Execution Checklist
- **Check Condition 1**: (a OR b) → "Double points"  
  - `a` (first order): False (prior orders = 2)  
  - `b` (membership): False (status = "Regular customer")  
  - **Result**: False  
- **Check Condition 2**: (c OR d) → "CNY 20 off"  
  - `c` (app): True (order_channel = "App")  
  - `d` (subtotal ≥200): False (subtotal = 86)  
  - **Result**: True → **Select "CNY 20 off"**  
- **Feedback Conflict**: Historical submission "CNY 20 off" was incorrect.  
  - Re-evaluate conditions for structural alignment.  
- **Check Condition 3**: (e OR f) → "Free shipping"  
  - `e` (store-brand item): True (product_brands = "Includes a store-brand item")  
  - `f` (Saturday): False (order_day = "Wednesday")  
  - **Result**: True → **Select "Free shipping"**  

## Cautions
- Conditions' exact structure may differ from assumed workflows.  
- Feedback rules out "CNY 20 off", requiring re-evaluation of condition prioritization.  
- Default "No promotion" applies only if all conditions are explicitly false.  
Current observations and environment feedback always override this skill.