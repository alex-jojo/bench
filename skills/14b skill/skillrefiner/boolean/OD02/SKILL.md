---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.

## Checkout Procedure
Evaluate conditions in strict sequence:  
1) If a (first order) AND d (subtotal ≥ CNY200) are true → apply 'Double points' immediately.  
2) If d (subtotal ≥ CNY200) AND e (store-brand item) are true → apply 'CNY 20 off' immediately.  
3) If c (app order) AND f (weekend placement) are true → apply 'Free shipping' immediately.  
If none of the above apply, use default 'No promotion'.  

## Store Evidence
Use observations to confirm fact truth values (a, b, c, d, e, f) and apply the above rules strictly.  

## References
- 'Double points' requires a AND d (or b AND c per Cluster 1, but only if a AND d fail).  
- 'Free shipping' requires c AND f (per Cluster 0, overriding other factors).  
- Explicit priority: Earlier conditions in the sequence take precedence over later ones (per Cluster 100/101).