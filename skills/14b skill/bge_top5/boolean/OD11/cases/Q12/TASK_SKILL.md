<trajectory_skill id="H02">


**Provisional Skill for Instance H02**  
When the customer is a **Member** (b) but the order was placed via **Website** (¬c), has a **subtotal < CNY 200** (¬d), and was placed on a **weekday** (¬f), the promotion defaults to **"No promotion"**.  

**Observations:**  
- **Confirmed:** The order does **not** qualify for "Free shipping" because:  
  - The subtotal (CNY 86) fails **d** (requires ≥ CNY 200).  
  - The order was placed on a **weekday** (¬f), failing the weekend condition.  
  - The order channel is **Website** (¬c), excluding app-specific promotions.  
- **Unresolved Alternatives:** Other conditions (e.g., store-brand items **e**) are untested here but could override defaults in different scenarios.  

**Guidance for Future Cases:**  
Check if **d** (subtotal ≥ CNY 200) or **f** (weekend) is met **and** whether the order channel is **app** (c). If not, default to **"No promotion"**.
</trajectory_skill>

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

<trajectory_skill id="H08">


**Skill:**  
If the customer's first order (a), placed via the app (c), and with a merchandise subtotal ≥ CNY 200 (d), then apply **"Free shipping"**. This is supported by **H08**, where these conditions were met but "Double points" was incorrectly submitted.  

**Unresolved alternatives:**  
- The conditions for "CNY 20 off" (e.g., store-brand item + membership/weekend) are untested here (e is true, but b and f are false).  
- "Double points" may apply under other untested combinations (e.g., b + f).  

**Instance-specific guidance:**  
Prioritize **a + c + d** → "Free shipping" when applicable. Avoid assuming "Double points" unless b and f are both true.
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