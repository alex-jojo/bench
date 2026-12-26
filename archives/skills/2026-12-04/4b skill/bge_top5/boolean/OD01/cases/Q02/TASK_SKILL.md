<trajectory_skill id="H01">


The order meets multiple conditions: the customer is a member (b), ordered via the app (c), has a store-brand item (e), and placed the order on Saturday (f). The subtotal (d) is over 200 CNY. The submitted label "CNY 20 off" was incorrect, implying the first true condition was not tied to the subtotal. 

**Skill:**  
The first true condition is likely **(b AND c)** (member + app order), leading to **"Double points"**. The correct promotion is **"Double points"**. 

**Unresolved Alternative:**  
If the first true condition is **(f)** (Saturday), the promotion could be **"Free shipping"**. However, the presence of both member status and app usage (b and c) strongly suggests the first condition is (b AND c), aligning with "Double points." 

**Instance-Specific Guidance:**  
Prioritize conditions involving membership (b) and app usage (c) first, as they are more likely to trigger promotions like "Double points." If the order is on a weekend (f), "Free shipping" could also apply, but the combination of b and c takes precedence.
</trajectory_skill>

<trajectory_skill id="H06">


The submitted label "Free shipping" was incorrect. The order does not meet any of the three conditions (a-f) because:  
- **a** (first order): 2 prior orders → false.  
- **b** (Member): "Regular customer" → false.  
- **c** (app): Website → false.  
- **d** (subtotal ≥ CNY 200): 86 CNY → false.  
- **e** (store-brand item): Third-party brands → false.  
- **f** (Saturday/Sunday): Wednesday → false.  

Since all conditions are false, the **default** ("No promotion") applies.  

**Skill**: If none of the six facts (a-f) are true, the default promotion ("No promotion") is applied.  
**Unresolved alternative**: Could there be a hidden condition not covered by the six facts? However, the task structure explicitly states that all six facts are used once across the conditions.  

**Label**: "No promotion" (correct).
</trajectory_skill>

<trajectory_skill id="H09">


The order has a store-brand item (e) and was placed on Saturday (f), both of which are true. The customer is a member (b) and placed via app (c), and is a first order (a). The subtotal is below 200 CNY (d is false). 

**Skill Induction:**  
The conditions likely prioritize **Saturday (f)** or **store-brand item (e)** for "Free shipping". The customer being a member (b) and using the app (c) might trigger "Double points", but the order's Saturday placement and store-brand item suggest "Free shipping" is the correct promotion. The submission of "No promotion" was incorrect, so the correct label is **"Free shipping"**.  

**Instance-Specific Guidance:**  
- **Conditions:** If (f or e) → "Free shipping"; else, check other conditions.  
- **Unresolved Alternative:** If the conditions prioritize member/app (b/c) for "Double points", but the Saturday/day condition (f) is checked first.  

**Markdown Skill:**  
```markdown  
If the order is placed on Saturday (f) or includes a store-brand item (e), apply "Free shipping".  
```
</trajectory_skill>

<trajectory_skill id="H11">


The order is a first order (a is true), placed via the app (c is true), with a subtotal over 200 (d is true), and on Saturday (f is true). The membership is "Regular customer" (b is false), and the product brands are third-party (e is false). 

**Conditions evaluated:**
1. **a (first order)** → True. This would trigger the promotion for first orders, likely "Double points".
2. **c (app) AND d (subtotal ≥ 200)** → True (c and d are true), but since condition 1 is already true, this is not evaluated.
3. **f (Saturday)** → True, but again, condition 1 takes precedence.

**Feedback analysis:** The submitted "Free shipping" was incorrect, ruling out this promotion. The correct promotion must be the one tied to the first true condition (a), which is "Double points".

**Skill:**  
- **First order (a)** → "Double points".  
- **App (c) + Subtotal ≥ 200 (d)** → "Free shipping" (but not applicable here).  
- **Saturday (f)** → "CNY 20 off" (not applicable).  

**Unresolved alternative:** If the first condition is a AND c, the promotion could be "Free shipping", but the feedback confirms this is incorrect. Thus, "Double points" is the confirmed promotion.  

**Label:** "Double points"
</trajectory_skill>

<trajectory_skill id="H18">


The order has a subtotal of 218 CNY (≥200), includes a store-brand item (e), and was placed on Saturday (f). The three conditions are evaluated in order:  

1. **Condition 1 (a):** First order (false).  
2. **Condition 2 (b):** Membership is "Regular customer" (false).  
3. **Condition 3 (d + e + f):** Subtotal ≥200 (true) and includes a store-brand item (true), triggering "Free shipping" (as per the promotion logic).  

**Feedback Analysis:**  
The submitted label "CNY 20 off" was incorrect, ruling out this option. The correct promotion is "Free shipping" (Condition 3).  

**Skill:**  
If an order has a subtotal ≥200 and includes a store-brand item, apply "Free shipping". Unresolved alternative: "CNY 20 off" might apply if the subtotal ≥200 but no store-brand item.  

**Answer:**  
"Free shipping"
</trajectory_skill>