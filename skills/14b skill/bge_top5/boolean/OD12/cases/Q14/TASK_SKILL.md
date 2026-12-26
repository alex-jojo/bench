<trajectory_skill id="H02">


**Skill:**  
When a customer is a **Member** (b) **and** placed the order through the **App** (c), the promotion applied is **"CNY 20 off"**. This is supported by trajectory **H02**, where these two facts were true, and the correct label was "CNY 20 off".  

**Unresolved Alternatives:**  
- The conditions for "Double points" or "Free shipping" remain untested in this case, as their required facts (e.g., subtotal ≥ CNY 200, store-brand item, weekend order) were false.  
- The exact structure of the three conditions is inferred from this example, but other combinations of facts could theoretically apply in different scenarios.  

**Instance-Specific Guidance:**  
- Prioritize checking **b (Membership)** and **c (App channel)** first, as their combination directly maps to "CNY 20 off" in this instance.  
- If both are true, apply "CNY 20 off" unless overridden by a higher-priority condition (not observed here).
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
When evaluating promotions, prioritize conditions that combine membership and order channel first. In this case, the customer is a **Member** (b) and placed the order via the **App** (c), which together trigger a promotion (likely "Double points"). The presence of a store-brand item (e) and weekend order (f) are secondary but do not override earlier conditions.  

**Observations:**  
- **b (Member)** and **c (App)** are true, satisfying a condition that maps to "Double points."  
- The submitted "No promotion" is incorrect because the first true condition (b AND c) applies.  
- **Unresolved:** The exact mapping of conditions to promotions (e.g., "Double points" vs. "CNY 20 off") is not explicitly defined, but the priority of conditions ensures the correct label is not "No promotion."  

**Future Guidance:**  
Check for **Member + App** combinations first, as they likely trigger "Double points." If false, evaluate **store-brand + weekend** (e AND f) for "Free shipping" or other options. Default to "No promotion" only if all conditions fail.  

**Trajectory IDs:** H05 (incorrect submission).
</trajectory_skill>

<trajectory_skill id="H13">


**Skill for Instance H13**  
If the customer is a first-time order (a) **AND** a member (b), apply **"CNY 20 off"**.  

**Observations:**  
- Trajectory H13 confirms that **a (first order)** and **b (member)** are true, and the correct promotion is **"CNY 20 off"**.  
- The order channel (c: Website) and merchandise subtotal (d: <200) are false, and **f (Saturday)** is true but not required for this condition.  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving **f** or **e**) are untested in this case but could apply in different scenarios.  
- The exact order of conditions (which is evaluated first) is not fully specified here, but the feedback confirms this rule holds for this instance.  

**Instance-Specific Guidance:**  
Prioritize checking **a AND b** for **"CNY 20 off"** when both are true. If false, proceed to evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If the order was placed via the app **and** the merchandise subtotal is at least CNY 200, apply **Free shipping**.  

**Observations from H15:**  
- `c` (app) and `d` (subtotal ≥ 200) are both **true**, triggering "Free shipping."  
- `e` (store-brand item) is **false** (third-party brands), so conditions involving `e` are irrelevant here.  
- `a` (first order) and `b` (Member) are **false** (prior orders = 2, status = Regular customer).  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving `e` or `f`) may apply in different cases but are not tested here.  
- The exact structure of the three ordered conditions remains partially unknown.  

**Instance-Specific Guidance:**  
Prioritize checking `c AND d` for "Free shipping" when applicable.
</trajectory_skill>

<trajectory_skill id="H19">


**Provisional Skill for Instance H19**  
- **Observations**:  
  - The customer is a **Member** (b = true) and placed the order via the **App** (c = true).  
  - The **merchandise subtotal** is **CNY 86** (d = false), and no **store-brand items** (e = false).  
  - The **submitted label** "Free shipping" was **incorrect**, implying the promotion is not triggered by conditions involving **d**, **e**, or **f**.  

- **Inferred Condition**:  
  The promotion **"CNY 20 off"** applies when **b (Member)** and **c (App)** are true, **not** "Free shipping".  

- **Unresolved Alternatives**:  
  - Other conditions (e.g., **d** or **a**) are untested here but may apply in different cases.  
  - The exact structure of the three ordered conditions remains partially unknown.  

- **Guidance for Future Cases**:  
  Prioritize **b AND c** as a trigger for **"CNY 20 off"**. Avoid assuming **d** or **e** are required for "Free shipping" in similar scenarios.  

**Cited Trajectory**: H19 (incorrect "Free shipping" submission).
</trajectory_skill>