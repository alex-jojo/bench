---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.

## Checkout Procedure
1. Evaluate the three ordered conditions in sequence. Apply the first condition that is explicitly true based on the six facts (a-f).  
2. If none of the three conditions are satisfied, apply the default promotion option.  
3. Do not assume promotions apply based on partial fact fulfillment; strictly adhere to defined condition requirements.  
4. For 'CNY 20 off', verify both d (subtotal ≥ CNY 200) AND e (store-brand item) are true.  
5. For 'Double points', only apply if (a AND b) OR (c AND d) are explicitly true.  

## Store Evidence
Use observations to confirm fact truth values. Prioritize checking d (subtotal), e (store-brand item), and f (weekend order) as primary triggers.  

## References
- If d+e are true, apply 'CNY 20 off' immediately (Cluster 0).  
- If no conditions are met, apply 'No promotion' (Clusters 2/3/101).  
- Avoid misapplying 'Double points' without verifying its explicit condition (Cluster 102).  
- Evaluate conditions in strict order; do not revisit earlier conditions after a match (Cluster 103).  
