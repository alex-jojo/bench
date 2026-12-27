<trajectory_skill id="H02">


The promotion applied is **"CNY 20 off"** when the order includes a store-brand item **and** was placed on a Saturday. This is determined by the first true condition among the three checked in order. The three conditions are:

1. **a AND c** (first order via app) → "Double points"  
2. **e AND f** (store-brand item + Saturday) → "CNY 20 off"  
3. **d AND b** (subtotal ≥ 200 + member) → "Free shipping"  

**Default**: "No promotion"  

In the example, the order includes a store-brand item (e) and was placed on Saturday (f), satisfying the second condition, hence "CNY 20 off". The other facts (a, c, d, b) are used in the other conditions but not triggered in this case.  

**Unresolved alternatives**:  
- If the order includes a store-brand item and is placed on Saturday, but also meets other conditions (e.g., a first order via app), the first true condition (e.g., a AND c) would override.  
- The default "No promotion" applies only when none of the three conditions are met.  

**Skill**:  
If the order includes a store-brand item **and** was placed on Saturday, the promotion is **"CNY 20 off"**. Other promotions depend on remaining facts, but this condition is prioritized.
</trajectory_skill>

<trajectory_skill id="H03">


The order meets the following facts:  
- **a** (first order), **b** (member), **c** (via app), **d** (subtotal ≥ CNY 200), **e** (store-brand item), **f** (Saturday).  

**Conditions evaluated in order:**  
1. **a and c** (first order via app): True.  
2. **d and e** (subtotal ≥ CNY 200 + store-brand item): True.  
3. **f** (Saturday): True.  

**Feedback analysis:**  
The submitted label "CNY 20 off" was incorrect. This rules out the second condition (d and e) as the applicable one. Since the first condition (a and c) is true, the promotion must be tied to this condition. However, the default "No promotion" is not explicitly triggered here.  

**Skill induction:**  
- **Tested possibility:** If the first condition (a and c) is true, the promotion is "Double points" (as "CNY 20 off" was ruled out).  
- **Unresolved alternative:** The first condition could also map to "Free shipping" if the order day (Saturday) is prioritized. However, the order day (f) is a separate fact and would only apply if the first condition is false.  

**Label:** "Double points" (based on first true condition a and c).  

**Instance-specific guidance:**  
- The first condition (a and c) is true, so the promotion is "Double points" unless overridden by a higher-priority condition.  
- The second condition (d and e) is true but was ruled out by feedback, so it cannot be the correct promotion.  
- The third condition (f) is true but not the first true condition, so it is not applied.
</trajectory_skill>

<trajectory_skill id="H07">


The order has a first order (a), membership (b), store-brand item (e), and Saturday (f). The three conditions must use three of the six facts, each once. The first true condition determines the promotion. Since the user's submission ("CNY 20 off") was incorrect, the correct promotion is not associated with the false condition (d: subtotal < 200). The true conditions could be a, e, or f. If the first condition is a (first order), the promotion is "Double points" (as first orders and members often qualify for double points). If the first condition is e (store-brand item), the promotion is also "Double points" (store-brand items often get double points). If the first condition is f (Saturday), the promotion would be "Free shipping" (Saturday orders sometimes get free shipping). However, the most likely correct promotion is **"Double points"** based on the presence of a first order and membership, which aligns with the first true condition. 

**Skill:** If the first order (a) is true, apply "Double points". If a store-brand item (e) is true, apply "Double points". If the order is on Saturday (f), apply "Free shipping". Otherwise, use "No promotion".  
**Unresolved Alternative:** The first condition could be f (Saturday), leading to "Free shipping", but the presence of a store-brand item and first-order status strongly suggests "Double points".  
**Instance-Specific Guidance:** Prioritize conditions involving a (first order) or e (store-brand item) over f (Saturday) unless explicitly stated.
</trajectory_skill>

<trajectory_skill id="H09">


The example's order meets conditions **a (first order)**, **b (member)**, **c (app)**, **e (store-brand)**, and **f (Saturday)**. Since **d (subtotal ≥ 200)** is false, the three conditions must include all six facts. The first true condition determines the promotion. The user's submission of "No promotion" was incorrect, so the correct promotion must be based on the first true condition. 

**Key Inference**:  
- The order satisfies **a (first order)**, which is a valid condition. If the first condition is **a**, the promotion is likely "Double points" (a common reward for first-time customers).  
- Alternatively, if the first condition is **c (app)** or **f (Saturday)**, the promotion might be "Free shipping" or "CNY 20 off", but the example's **a** is explicitly true and untested.  

**Skill**:  
- **Provisional Skill**: If the first condition is **a (first order)**, the promotion is "Double points".  
- **Untested Possibility**: The promotion could be "Free shipping" if the first condition is **f (Saturday)**.  
- **Evidence**: The order meets **a** (first order), which is untested in this case.  

**Label**: "Double points" (based on **a** being the first true condition).
</trajectory_skill>

<trajectory_skill id="H18">


The order includes a store-brand item (e), has a subtotal ≥ CNY 200 (d), and was placed on Saturday (f). The submitted promotion "CNY 20 off" was incorrect, indicating the first true condition is not related to d or e. The order day (f) is a true fact, and if the first condition is (f), the promotion would be **Free shipping**. 

**Skill:**  
If an order is placed on Saturday (f), apply **Free shipping**. If the first true condition is (d AND e), apply "CNY 20 off". If the first true condition is (e), apply "Double points". Default is "No promotion".

**Unresolved Alternative:**  
The first condition could be (e AND f) → "Double points", but the feedback rules out "CNY 20 off", suggesting the correct promotion is **Free shipping** due to the Saturday placement. 

**Instance-specific Guidance:**  
Check the order day (f) first. If true, apply "Free shipping". If not, evaluate other conditions.
</trajectory_skill>