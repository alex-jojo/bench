---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---
## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## References
Consult a linked note when its description applies to the order.

### Ordered Conditions
1. If (d AND e) are true, apply 'CNY 20 off'.
2. If (a AND b) are true, apply 'Double points'.
3. If (c AND f) are true, apply 'Free shipping'.

### Default
If all three conditions are false, apply 'No promotion'.

### Key Observations
- **Trace OD11/H17**: Only d was true, but the correct label was 'CNY 20 off'. This implies that d alone may not be sufficient, but when combined with e, it triggers the promotion.
- **Trace OD11/H05**: Both d and e were true, and 'CNY 20 off' was correct, confirming that (d AND e) triggers this promotion.
- **Trace OD11/H20**: All three conditions were false, leading to 'No promotion', confirming the default.
- **Trace OD11/H10**: Despite d and e being true, the label was 'No promotion', suggesting that other factors (like c or f) might have been unmet or that the conditions are more complex.
- **Trace OD11/H06**: a, b, d, e, f were true, but 'Double points' was incorrect, implying that (a AND b) may not be the sole condition for 'Double points' or that a higher-priority condition (like d AND e) takes precedence.
