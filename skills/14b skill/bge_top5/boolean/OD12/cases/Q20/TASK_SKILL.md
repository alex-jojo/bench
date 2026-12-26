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

<trajectory_skill id="H12">


**Skill:**  
Check for the following conditions in order:  
1. **First order (a) AND membership is "Member" (b)** → Apply "Double points" if true.  
2. **Order via app (c) AND subtotal ≥ CNY 200 (d)** → Apply "CNY 20 off" if true.  
3. **Includes store-brand item (e) AND placed on weekend (f)** → Apply "Free shipping" if true.  

**Observations from H12:**  
- a is **true** (first order), but b is **false** (membership is "Regular customer"), so condition 1 fails.  
- c and d are **false** (website, subtotal < 200), so condition 2 fails.  
- e is **true** (store-brand item), but f is **false** (Wednesday), so condition 3 fails.  
- **Default "No promotion"** applies.  

**Unresolved Alternatives:**  
- The mapping of conditions to labels ("Double points," etc.) is not explicitly confirmed here.  
- No evidence yet rules out other possible condition-label mappings.  

**Instance-Specific Guidance:**  
Prioritize checking the three conditions in sequence. If all fail, default to "No promotion."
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