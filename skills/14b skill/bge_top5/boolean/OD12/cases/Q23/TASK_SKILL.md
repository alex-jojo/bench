<trajectory_skill id="H08">


**Skill for Instance H08**  
- **Observations**:  
  - The order is the customer's first (a = true), subtotal ≥ CNY 200 (d = true), and includes a store-brand item (e = true).  
  - The customer is a "Member" (b = true), but the order was placed via the **Website** (c = false), and on **Saturday** (f = true).  

- **Condition Evaluation**:  
  - **Condition 1**: `a AND d` → **True** (first order + subtotal ≥ 200). This triggers **"CNY 20 off"**.  
  - **Condition 2** and **Condition 3** are irrelevant since Condition 1 is true.  

- **Error in Submission**:  
  - The submitted label **"Free shipping"** was incorrect because **Condition 1** (a AND d) takes precedence.  

- **Unresolved Alternatives**:  
  - No evidence rules out other condition mappings (e.g., `b AND e` for "Double points"), but **Condition 1** is the first applicable rule.  

**Guidance for Future Cases**:  
Prioritize checking `a AND d` (first order + subtotal ≥ 200) first, as it directly triggers **"CNY 20 off"**. Avoid assuming "Free shipping" unless `c OR f` is the first true condition.  

**Supporting Trajectory ID**: H08.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill for Instance H09:**
- **Observations:**  
  - Membership status is "Member" (b = true).  
  - Order placed on Saturday (f = true).  
  - Prior orders exist (a = false).  
  - Order channel is Website (c = false).  
  - Subtotal < CNY 200 (d = false).  
  - No store-brand items (e = false).  

- **Condition Evaluation:**  
  The first true condition is **b AND f** (Member + weekend order), which maps to **"Double points"**.  

- **Unresolved Alternatives:**  
  Other conditions (e.g., d AND e, c AND a) are false, so they are excluded. The default ("No promotion") is also excluded.  

- **Instance-Specific Guidance:**  
  For future cases where **b = true** and **f = true**, apply **"Double points"**. Do not assume the default unless all conditions fail.  

**Cited Trajectory ID:** H09 (incorrect submission of "No promotion" despite valid b + f condition).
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