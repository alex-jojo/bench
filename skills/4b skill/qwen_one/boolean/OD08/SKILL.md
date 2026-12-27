

```markdown
# Promotion Rule Skill

## Skill Description
Check the order's conditions in this sequence:
1. **Free shipping** if the merchandise subtotal is at least CNY 200 (d).
2. **Double points** if the order was placed on Saturday or Sunday (f).
3. **CNY 20 off** if the order includes a store-brand item and was placed through the app (e and c), or if it's the customer's first order (a).
4. **No promotion** if none of the above conditions are met.

## Instance-Specific Guidance
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.
- Check conditions in order of priority: d → f → (e and c or a).

## Unresolved Alternatives
- No unresolved alternatives identified; the rule consistently matches all provided examples.
```