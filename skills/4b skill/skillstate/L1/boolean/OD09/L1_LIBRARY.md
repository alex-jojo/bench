# L1 Skill Library

## OD09-001



The promotion applied by the store is **"Free shipping"** for orders that include a store-brand item (e) and were placed on Saturday or Sunday (f). 

**Skill:**  
If the order includes a store-brand item (e) and was placed on a Saturday or Sunday (f), then the promotion is **"Free shipping"**. This condition is tested by checking whether both e and f are true. If they are, the promotion applies; otherwise, the store defaults to "No promotion" or other applicable rules. 

**Rationale:**  
The three orders in the dataset show that the first and third orders (with e and f true) would qualify for "Free shipping" under this condition. The second order (e and f false) does not meet the criteria, resulting in "No promotion." The submitted label "CNY 20 off" is false because the conditions for that promotion (not explicitly shown here) are not met in any of the orders. This skill correctly identifies the applicable promotion based on the given facts.

## OD09-002



The promotion applied in this instance is **"CNY 20 off"**, as the order meets the condition of a merchandise subtotal of at least CNY 200 (d). The customer's submission of "Double points" was incorrect, indicating that the first true condition (d) triggered the "CNY 20 off" promotion. 

**Skill:**  
If the merchandise subtotal before discounts and excluding shipping is at least CNY 200, apply **"CNY 20 off"**. This condition is checked first, overriding other potential promotions like "Double points" or "Free shipping" if applicable. 

**Testable Condition:**  
If **d (merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200)** is true, then the promotion is **"CNY 20 off"**. If this condition is false, check subsequent conditions (e.g., app usage, weekend, or membership) in order, and default to **"No promotion"** if none apply. 

This rule aligns with the feedback that "Double points" was incorrect, confirming that the correct promotion for a subtotal ≥ CNY 200 is "CNY 20 off".

## OD09-003



The promotion is determined by evaluating three conditions in sequence:  
1. **If the customer is a first order (a) and placed the order through the app (c)**, apply **"Double points"**.  
2. **If the merchandise subtotal is at least CNY 200 (d) and the order includes a store-brand item (e)**, apply **"CNY 20 off"**.  
3. **If the order was placed on Saturday or Sunday (f)**, apply **"Free shipping"**.  
4. **Otherwise**, apply **"No promotion"**.  

This rule prioritizes the first applicable condition, ensuring promotions are applied based on the most specific criteria. The conditions use all six facts (a–f) exactly once across the three checks.

## OD09-004



The promotion is determined by evaluating the following conditions in order:  
1. **If the customer is a first order (a is true)**, apply **"Double points"**.  
2. **If the merchandise subtotal is at least CNY 200 (d is true)**, apply **"CNY 20 off"**.  
3. **If the order includes a store-brand item (e is true)**, apply **"Free shipping"**.  
4. **Otherwise**, apply **"No promotion"**.  

This logic aligns with the observed cases:  
- First two orders (a true) receive "Double points".  
- Third order (d true) receives "CNY 20 off" (overriding e, which is also true).  

**Testable condition**:  
If **a** is true → "Double points"; else if **d** is true → "CNY 20 off"; else if **e** is true → "Free shipping"; else "No promotion".  

This rule correctly rejects "No promotion" in all three cases, as the actual promotions are applied based on the first valid condition.

## OD09-005



The promotion applied is **"CNY 20 off"** when either:  
1. The customer is a **Member** (b) and the order was placed on **Saturday or Sunday** (f), **or**  
2. The merchandise subtotal is at least **CNY 200** (d) and the order includes a **store-brand item** (e).  

The conditions are evaluated in order, and the first true condition determines the promotion. If neither applies, the default is **"No promotion"**. This setup ensures that all provided observations correctly map to "CNY 20 off" for the given data.  

**Testable condition**: If (b and f) is true, apply "CNY 20 off"; otherwise, if (d and e) is true, apply "CNY 20 off"; otherwise, use the default.

## OD09-006



The promotion applied is **Double points** when the order is placed through the app (c) or when the merchandise subtotal is at least CNY 200 (d). This is determined by evaluating the conditions in order: if the order is placed via the app (c), the promotion is Double points. If not, but the subtotal meets the threshold (d), the promotion remains Double points. If neither condition applies, the default "No promotion" is used. 

**Skill:**  
If the order is placed through the app (c) or the merchandise subtotal is at least CNY 200 (d), then the promotion is **Double points**.  
**Testable Condition:**  
If (c OR d) is true, then the promotion is "Double points".
