

## Condition Evaluation Rules
1. Evaluate conditions in this exact order: a → b → c → d → e → f
2. Each condition maps to one label: a=Double points, b=CNY 20 off, c=Free shipping, d=No promotion (default)
3. Select the first true condition's mapped label; if all false, use the default label 'No promotion'

## Label Mapping
- Condition a (first order): Double points
- Condition b (Member status): CNY 20 off
- Condition c (app order): Free shipping
- Default (all false): No promotion

If order is first (prior_completed_orders == 0), select 'Double points'

If membership is 'Member', select 'CNY 20 off'
