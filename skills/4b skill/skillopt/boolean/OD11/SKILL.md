

Evaluate conditions in strict order (1st, 2nd, 3rd), selecting the first true condition. If all false, apply default 'No promotion'.

Map conditions to labels: 'Double points' for (Membership AND App ORDER), 'CNY 20 off' for (Subtotal >=200 AND Store-brand), 'Free shipping' for (Saturday AND Store-brand), default 'No promotion' otherwise.

If order_day is 'Saturday' OR 'Sunday', then 'Free shipping' applies first in condition order.

If prior_completed_orders is 0 → 'Double points' applies first in condition order.
