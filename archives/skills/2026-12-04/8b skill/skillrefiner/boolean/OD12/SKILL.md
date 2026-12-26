name: checkout-promotion
description: Choose the promotion applied by a store to the current order.

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## References
Consult a linked note when its description applies to the order.

---

### Condition Evaluation Rules
1. Evaluate conditions in strict order: (a AND c) → d → (e OR f)
2. Apply 'CNY 20 off' for first-time app orders (a AND c)
3. Apply 'Free shipping' only if d is false and f is true
4. Apply 'Double points' if membership (b) is true and no earlier conditions apply
5. Default to 'No promotion' if all conditions are false

### Promotion Mapping
- (a AND c): 'CNY 20 off'
- d: 'CNY 20 off' (if a/c false) or 'Free shipping' (if d is first true)
- (e OR f): 'Free shipping' only if d is false and f is true
- b: 'Double points' only if no earlier conditions apply