

## Condition Evaluation Rules
1. Check conditions in this order: a → b → c → d → e → f
2. Each condition maps to a unique promotion:
   - a: Double points
   - b: Free shipping
   - c: CNY 20 off
   - d: CNY 20 off
   - e: Free shipping
   - f: Double points
3. Select the first true condition's mapped promotion; if none are true, use default 'No promotion'
