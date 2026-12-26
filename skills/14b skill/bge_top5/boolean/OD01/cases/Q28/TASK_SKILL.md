<trajectory_skill id="H02">


**Skill for Instance H02**  
If the customer’s first order (a), includes a store-brand item (e), and was placed on a weekend (f), apply **"CNY 20 off"**.  

**Observations**:  
- Trajectory H02 confirms this combination (a, e, f) maps to "CNY 20 off".  
- Other conditions (e.g., involving membership status or subtotal) are irrelevant here because they are false.  

**Unresolved Alternatives**:  
- No evidence rules out other conditions (e.g., a different combination of facts) triggering "CNY 20 off" in other cases.  
- The exact structure of the three conditions remains partially ambiguous, but this instance supports the above rule.  

**Future Guidance**:  
Prioritize checking for (a AND e AND f) first when evaluating promotions. If true, apply "CNY 20 off".
</trajectory_skill>

<trajectory_skill id="H09">


**Skill Induction for Instance H09**  
- **Observations**:  
  - The order is the customer's first (a), they are a "Member" (b), placed via app (c), includes a store-brand item (e), and was placed on Saturday (f).  
  - Merchandise subtotal is **< CNY 200** (d is false).  
- **Confirmed Conditions**:  
  - At least one of the three conditions must be true (since "No promotion" is incorrect).  
  - The **most likely true condition** is **a AND b** (first order + member), which would trigger **"Double points"**.  
  - Alternatively, **e AND f** (store-brand + weekend) could trigger **"Free shipping"**.  
- **Unresolved Ambiguity**:  
  - The exact condition structure is unknown, but the presence of **a, b, e, f** rules out "CNY 20 off" (requires d).  
  - The correct promotion is either **"Double points"** or **"Free shipping"**, depending on the priority of conditions.  
- **Instance-Specific Guidance**:  
  - If the first condition checks **a AND b**, label **"Double points"**.  
  - If the first condition checks **e AND f**, label **"Free shipping"**.  
  - Avoid defaulting to "No promotion" when **a, b, e, f** are all true.  

**Provisional Skill**:  
> If the order is a first-time member's (a) and they are a "Member" (b), apply **"Double points"**. If the order includes a store-brand item (e) and was placed on Saturday/Sunday (f), apply **"Free shipping"**. Do not default to "No promotion" when these facts are present.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
When the customer's first order (a), placed via app (c), and merchandise subtotal ≥ CNY 200 (d), the applicable promotion is **"CNY 20 off"**, not "Free shipping". This overrides the weekend (f) and app channel (c) combination that might otherwise trigger "Free shipping".  

**Unresolved Alternative:**  
The exact condition for "Free shipping" remains ambiguous, as it could require a store-brand item (e) or membership (b), both of which are false here.  

**Instance-Specific Guidance:**  
Check if "CNY 20 off" applies to first-time app users with subtotal ≥ CNY 200. Rule out "Free shipping" unless store-brand items (e) or membership (b) are present.  

**Supporting Trajectory ID:** H11 (incorrect submission of "Free shipping" confirmed).
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
For orders placed on weekends (f) by members (b) via the app (c), the promotion is **"Double points"**. This is supported by trajectory H14, where the submitted "No promotion" was incorrect, and the conditions b (Member), c (App), and f (Saturday) are all true. The evidence rules out "No promotion" and aligns with **Double points** as the correct label. Unresolved: Whether other conditions (e.g., subtotal or brand) could override this, but they are false here.  

**Instance-specific guidance:**  
- If the first condition checks **(b AND c)**, it triggers **Double points**.  
- If the third condition checks **f**, it might trigger **Free shipping**, but **Double points** is more likely given the membership and app usage.  
- **CNY 20 off** and **No promotion** are ruled out due to insufficient criteria (d and e are false).
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
When the order is placed on a weekend (f = true) and the customer is a member (b = true), but the order was not placed via the app (c = false) and the subtotal is below CNY 200 (d = false), the promotion is **not "Double points"**. This observation rules out the possibility that condition 1 (e.g., b + a) or condition 2 (e.g., c + d) applies here. Instead, the true condition likely involves f (weekend) or e (store-brand item), but since e is false, the promotion must map to the condition that includes **f**. The correct label is likely **"Free shipping"** or **"CNY 20 off"**, but further data is needed to distinguish between them.  

**Supporting Trajectory ID:** H15.  
**Unresolved Alternative:** The exact mapping of conditions to labels (e.g., whether f triggers "Free shipping" or "CNY 20 off") remains ambiguous without additional examples.
</trajectory_skill>