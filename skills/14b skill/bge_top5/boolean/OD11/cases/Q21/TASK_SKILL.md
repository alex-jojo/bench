<trajectory_skill id="H05">


**Provisional Skill (Instance-Specific Guidance):**  
When an order includes a store-brand item **and** has a merchandise subtotal ≥ CNY 200, the promotion applied is **"CNY 20 off"** (Trajectory H05).  

**Unresolved Alternatives:**  
- The weekend order (fact f) and other fact combinations (e.g., membership status, channel) are untested in this case and may influence other conditions.  
- The default promotion remains unknown unless all conditions are false.  

**Key Observations:**  
- Facts **d (≥200)**, **e (store-brand item)**, and **f (weekend)** were true, but **only d and e** directly triggered the "CNY 20 off" promotion here.  
- Fact **b (membership)** and **a (first order)** were false, and **c (app channel)** was false, ruling out their inclusion in this condition.
</trajectory_skill>

<trajectory_skill id="H07">


```markdown
**Skill for Instance H07:**

**Observations:**
- The order includes a store-brand item (fact e = true) and was placed on a weekend (fact f = true).
- The customer has prior orders (a = false), is a "Regular customer" (b = false), used the Website (c = false), and the subtotal is < CNY 200 (d = false).

**Provisional Rule:**
- **If** an order includes a store-brand item **and** was placed on a weekend (e AND f), apply **"Free shipping"**.
- **Else**, check other conditions (not triggered here).

**Unresolved Alternatives:**
- The exact mapping of conditions to labels (e.g., whether e + f maps to "Free shipping" or another label) is not fully confirmed, but this instance supports that e + f triggers a promotion.

**Instance-Specific Guidance:**
- For future cases where e and f are true, prioritize "Free shipping" over "CNY 20 off" unless other conditions override it.
- The submitted "CNY 20 off" is invalid here because the subtotal (d) is below CNY 200, and membership status (b) is false.
```
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
If the order is placed via the app (c) **and** the merchandise subtotal is ≥CNY 200 (d), apply **Free shipping**. This combination (c AND d) is the first true condition in the evaluation order, overriding other facts.  

**Observations from H09:**  
- **True facts:** a (first order), c (app), d (subtotal ≥200), e (store-brand item), f (weekend).  
- **Incorrect submission:** "No promotion" (default) was ruled out because **c AND d** triggers **Free shipping**.  
- **Untested possibilities:** Whether other conditions (e.g., e AND f → CNY 20 off) are also true but irrelevant due to evaluation order.  

**Instance-Specific Guidance:**  
Prioritize checking **c AND d** first for **Free shipping**. Even if other conditions (e.g., e AND f) are true, they are irrelevant if an earlier condition is met.  

**Unresolved Alternatives:**  
The exact structure of the three conditions is unknown, but **c AND d** is confirmed as a valid trigger for **Free shipping**. Other promotions (e.g., CNY 20 off) may apply in different scenarios but are not tested here.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill for Instance H18**  
- **Observations**:  
  - The customer is a **Member** (fact `b` is true) and placed the order via the **App** (fact `c` is true).  
  - The **merchandise subtotal** is **CNY 218** (fact `d` is true), and the order includes a **store-brand item** (fact `e` is true) on a **Saturday** (fact `f` is true).  

- **Inferred Rule**:  
  The first condition in the ordered list likely checks for **membership status** (`b`). Since `b` is true, the promotion **"Double points"** applies, overriding the default "No promotion."  

- **Unresolved Alternatives**:  
  - The exact order of the three conditions is unknown, but `b` being true suggests it is the **first applicable condition**.  
  - Other conditions (e.g., `d` for "Free shipping" or `e` and `f` for "CNY 20 off") may also apply but are **not evaluated** due to the prioritization of `b`.  

- **Future Guidance**:  
  Always prioritize **membership status** (`b`) as a standalone condition for "Double points" if it is true. If `b` is false, evaluate other conditions in order.  

**Cited Trajectory**: H18 (feedback confirms "No promotion" is incorrect).
</trajectory_skill>

<trajectory_skill id="H20">


**Skill for Instance H20**  
If the customer’s order meets **none** of the following conditions in order:  
1. `a AND b` (first order **and** membership status is "Member")  
2. `c AND d` (placed via app **and** subtotal ≥ CNY 200)  
3. `e OR f` (includes store-brand item **or** placed on weekend),  
then apply the **default promotion: "No promotion"**.  

**Observations from H20**:  
- `a` (first order) and `d` (subtotal ≥ 200) are true, but `b` (membership) and `c` (app) are false, so **Condition 1** fails.  
- `c` is false, so **Condition 2** fails.  
- `e` is false, but `f` (Saturday) is true, so **Condition 3** would be true **unless** `e OR f` is structured as a single condition (as in this case). However, since the correct answer was "No promotion," this suggests **Condition 3** is not `e OR f` but a different combination.  

**Unresolved Alternative**:  
The exact structure of the three conditions remains ambiguous. While `a AND b`, `c AND d`, and `e OR f` align with the facts and feedback, the feedback rules out any promotion being triggered by `f` (Saturday) alone. Further data is needed to confirm whether `e OR f` is a valid condition or if the third condition involves a different fact combination.  

**Instance-Specific Guidance**:  
For future cases, prioritize checking `a AND b`, then `c AND d`, then `e OR f` in order. If all fail, default to "No promotion."
</trajectory_skill>