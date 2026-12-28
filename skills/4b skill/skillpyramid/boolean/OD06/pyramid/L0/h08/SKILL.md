---
name: OD-od06-h08
description: |
  The example demonstrates that when none of the three conditions (each combining two distinct facts) are met, the default promotion (\"No promotion\") applies. The three conditions in this case are:
---

The example demonstrates that when none of the three conditions (each combining two distinct facts) are met, the default promotion ("No promotion") applies. The three conditions in this case are:  
1. **(a AND b)** → "Double points" (first-time order and member)  
2. **(c AND d)** → "CNY 20 off" (app order and subtotal ≥ 200)  
3. **(e AND f)** → "Free shipping" (store-brand item and weekend order)  

In the example, the customer is a member (b is true) but not a first-time order (a is false), placed via the website (c is false), has a subtotal below 200 (d is false), no store-brand items (e is false), and ordered on Wednesday (f is false). None of the three conditions are true, so the default ("No promotion") is applied.  

**Skill**:  
If none of the three conditions (each combining two distinct facts) are met, the default promotion ("No promotion") is applied. The conditions are structured to prioritize specific combinations of facts, but the exact logic depends on the instance.  

**Unresolved Alternative**:  
The conditions could be structured differently (e.g., using OR instead of AND or different fact pairings), but the example confirms that the default is used when no conditions are satisfied.
