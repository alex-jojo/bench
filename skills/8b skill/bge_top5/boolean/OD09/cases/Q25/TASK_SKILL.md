<trajectory_skill id="H02">


The observations establish that the customer's order meets conditions a (first order), c (app), and d (subtotal ≥ CNY 200). The submitted label "Double points" was incorrect. 

**Skill Induction:**  
The conditions likely prioritize **a (first order)** or **d (subtotal ≥ 200)**. Since the customer is a "Regular customer" (not a "Member"), promotions tied to membership (e.g., "Double points") are ruled out. The subtotal exceeding CNY 200 suggests "CNY 20 off" is a strong candidate, but the exact mapping of conditions to promotions remains unresolved. The feedback invalidates "Double points," leaving "CNY 20 off," "Free shipping," or "No promotion" as possibilities. The most plausible answer, given the subtotal, is **"CNY 20 off"**, but this is not definitively confirmed without explicit condition-label mappings.  

**Unresolved Alternative:**  
The promotion could also depend on other untested conditions (e.g., app usage or store-brand items), but the feedback eliminates "Double points" as a valid option.
</trajectory_skill>

<trajectory_skill id="H03">


Based on the example where the submitted label "Free shipping" was incorrect, the correct promotion must be one of the other options. The order includes a subtotal of CNY 218 (≥200) and a store-brand item (fact d and e), which strongly suggests "CNY 20 off" as the applicable promotion. The weekend placement (fact f) might trigger "Free shipping," but the feedback rules out this option, indicating that the conditions for "Free shipping" were not met. 

**Skill Induction:**  
Observations establish that when a store-brand item (e) and a subtotal ≥200 (d) are present, the promotion is likely "CNY 20 off." However, the weekend (f) does not override this, as "Free shipping" was incorrectly submitted. This rules out "Free shipping" as the correct promotion for this case. The conditions for "Double points" (b) are invalid due to the customer being a "Regular customer," and "No promotion" remains untested.  

**Instance-Specific Guidance:**  
- **Triggers for "CNY 20 off":** Subtotal ≥200 (d) + store-brand item (e).  
- **Invalidates "Free shipping":** The weekend (f) does not satisfy the conditions for this promotion.  
- **Unresolved Alternative:** The exact conditions for "Free shipping" may require additional criteria not met in this case (e.g., a minimum subtotal threshold or a specific day).  

**Label:** "CNY 20 off" (correct), "Free shipping" (incorrect).
</trajectory_skill>

<trajectory_skill id="H05">


- **Observations**: The order is a first-time purchase (a), the customer is a member (b), and the order was placed via the app (c). The subtotal (86 CNY) and order day (Wednesday) disqualify facts d and f. The submitted label "No promotion" was incorrect, implying at least one condition is true.  
- **Established**: Fact **a** (first order) and **b** (membership) are true. If the first condition (e.g., a ∧ b) is prioritized, it maps to "Double points."  
- **Unresolved**: The exact condition-to-promotion mapping is inferred but not explicitly stated. Other conditions (e.g., c, d, e, f) could also trigger promotions, but this instance rules out "No promotion."  
- **Skill**: If a first-time member (a ∧ b) is the first true condition, apply "Double points." However, this depends on the condition hierarchy, which remains unverified.  

**Instance-Specific Guidance**: Prioritize conditions involving first-time orders (a) and membership (b) when evaluating promotions. Avoid defaulting to "No promotion" if a or b is true.
</trajectory_skill>

<trajectory_skill id="H07">


The observations establish that the order meets conditions a (first order), b (member), and d (subtotal ≥ CNY 200). Since the submitted label "Free shipping" was incorrect, the correct promotion must be determined by the first true condition in the ordered list. If the first condition is a (first order), the promotion would be "Double points". However, the example's feedback rules out "Free shipping", leaving "Double points", "CNY 20 off", or "No promotion" as possibilities. The evidence does not definitively resolve which condition (a, d, or another) triggers the promotion, but the presence of a (first order) suggests "Double points" is a viable candidate. 

**Skill:**  
When a customer places their first order (a = true) and is a member (b = true), the promotion is likely "Double points", unless another condition (e.g., d = true) is prioritized. The example's incorrect submission of "Free shipping" rules out that option, but the correct promotion remains unresolved without knowing the exact condition order.  

**Instance-specific guidance:**  
- The order's a, b, and d facts are true, but their priority in the condition list determines the outcome.  
- "Free shipping" is invalid here, but "Double points" or "CNY 20 off" could apply depending on condition precedence.  
- Unresolved: The exact condition order (e.g., whether a or d is checked first) remains unknown.
</trajectory_skill>

<trajectory_skill id="H14">


- **Observations**: In the instance, the order meets **fact d** (subtotal ≥200), **fact e** (store-brand item), and **fact f** (Saturday). The submitted label "CNY 20 off" was correct, indicating that **fact d** was the first true condition evaluated.  
- **Skill**: If **fact d** (subtotal ≥200) is the first true condition in the ordered conditions, the promotion is **"CNY 20 off"**. Other facts (e.g., e, f) may also be true but do not override this outcome if d is prioritized.  
- **Unresolved Alternative**: The order’s Saturday placement (fact f) could trigger a different promotion (e.g., "Double points"), but since **d** was evaluated first, it took precedence.  
- **Guidance**: Prioritize **fact d** in conditions to ensure "CNY 20 off" applies when subtotal ≥200, even if other facts (e, f) are also true.
</trajectory_skill>