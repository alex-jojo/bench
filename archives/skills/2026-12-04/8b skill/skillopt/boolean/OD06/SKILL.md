

## Condition Evaluation Rules
1. Check conditions in this order: a → b → c → d → e → f
2. First true condition determines promotion:
   - a: Double points
   - b: CNY 20 off
   - c: Free shipping
   - d: No promotion (default)
3. If all conditions false, use default 'No promotion'

## Promotion Mapping Logic
- Store-brand item (e) + Saturday (f) → Free shipping
- Membership (b) → CNY 20 off
- App order (c) → Double points
- Subtotal ≥200 (d) → No promotion (default)
