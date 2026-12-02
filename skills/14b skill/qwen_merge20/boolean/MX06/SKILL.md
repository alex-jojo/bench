

# Merged Priority Labeling Skill for Email Emails

## **Decision Procedure**
Evaluate the email using the **three ordered conditions** below, in sequence. If none apply, use the **default (P3)**. Conditions are prioritized in the order listed.

---

### **Condition 1: Service Failure with Business Impact**
- **Rule:** If **a (service failure)** is true **and** **b (customer business affected)** is true, **regardless of other factors**, assign **P0**.
- **Evidence:**  
  - H13: `b ∧ c` → P0 (but this is a special case).  
  - H16: `a ∧ d ∧ e` → P1 (but H10/H12 show `a ∧ d` → P0).  
  - **Key Conflict Resolution:** H10/H12 confirm that `a ∧ d` alone triggers **P0**, overriding other factors.  
- **Instance-Specific Guidance:**  
  - **P0** is reserved for **service failures (a)** with **business impact (b)** or **deadlines (d)** when **executive involvement (e)** is present (H10/H12).  

---

### **Condition 2: Executive Urgency or Deadline + Urgency**
- **Rule:** If **e (executive sender)** is true **and** **f (urgent request)** is true **or** **d (deadline)** is true, assign **P1**.  
- **Evidence:**  
  - H08: `e ∧ f` → P1 (confirms P1, not P2 as in H01/H07).  
  - H14: `e ∧ d` → P1.  
  - H12: `a ∧ d` → P0 (not P1, but this is covered in Condition 1).  
- **Unresolved Alternatives:**  
  - `d ∧ f` alone may map to **P1** (H02, H08) or **P2** (H01, H07). Confirmed by H08: `d ∧ f` → **P1**.  

---

### **Condition 3: Business Impact with Workaround**
- **Rule:** If **b (customer business affected)** is true **and** **c (no workaround)** is false (workaround exists), assign **P1**.  
- **Evidence:**  
  - H11: `b ∧ ¬c` → P1.  
  - H15: `b ∧ ¬c` → P1 (even without service failure or deadline).  
  - H18: `a ∧ b ∧ d` → P1 (but Condition 1 takes precedence).  

---

### **Default (P3)**
- **Rule:** If none of the above conditions apply, assign **P3**.  
- **Evidence:**  
  - H03: `¬a ∧ ¬b ∧ ¬d ∧ ¬e` → P3 (even with `f` or `c`).  
  - H17: `e ∧ f` → P2 (but H08 contradicts this, confirming `e ∧ f` → **P1**).  

---

## **Key Conflicts and Resolutions**
1. **`d ∧ f` Priority:**  
   - **H01/H07** claim `d ∧ f` → P2.  
   - **H02/H08** confirm `d ∧ f` → **P1** (overriding H01).  
   - **Resolution:** `d ∧ f` → **P1** (as in H02/H08).  

2. **Executive Priority:**  
   - **H05:** `e` → P0 (but H14/H19 show `e` + other factors → P1/P0).  
   - **Resolution:** `e` alone does **not** trigger P0. Use `e ∧ d` → P1 or `e ∧ c` → P0 (H19).  

3. **Service Failure (a) with No Workaround (c):**  
   - **H20:** `a ∧ c ∧ ¬b` → P1.  
   - **H13:** `b ∧ c` → P0.  
   - **Resolution:** `a ∧ c` → P1 (only if `b` is false).  

---

## **Final Skill Summary**
> **Priority Labeling Rule:**  
> - **P0** if:  
>   - `a ∧ b` (service failure + business impact), **or**  
>   - `e ∧ c` (executive sender + no workaround).  
> - **P1** if:  
>   - `e ∧ d` (executive + deadline), **or**  
>   - `e ∧ f` (executive + urgent request), **or**  
>   - `b ∧ ¬c` (business affected + workaround exists), **or**  
>   - `a ∧ d` (service failure + deadline).  
> - **P3** otherwise.  

> **Note:** Conditions are evaluated in order. `a ∧ b` (P0) and `e ∧ c` (P0) take precedence over all others. `d ∧ f` → **P1**, not P2 (as per H08).