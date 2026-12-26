checkout-promotion

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## References
Consult a linked note when its description applies to the order.

### Promotion Rules
1. Evaluate conditions in strict priority order: **a → (b AND c) → d → e → f**
2. Apply the first true condition's promotion immediately
3. Use 'No promotion' only if all conditions are explicitly false

### Condition Mapping
- **a** (first order) → "Double points"
- **b AND c** (member + app) → "CNY 20 off"
- **d** (subtotal ≥200) → "Free shipping"
- **e** (store-brand item) → "Double points"
- **f** (Saturday/Sunday) → "CNY 20 off"

### Guardrails
- Always verify all conditions in sequence before defaulting
- Never prioritize store-brand items (e) or day-of-week (f) over sequence rules
- Treat 'Free shipping' (f) as a separate condition after subtotal (d)