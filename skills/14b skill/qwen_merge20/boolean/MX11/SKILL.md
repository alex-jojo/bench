

# Priority Assignment Skill for Email Emails

## **Decision Procedure**

Evaluate the email in this order. The **first true condition** determines the priority. If all are false, use **P3**.

---

### **Condition 1: P0 (Most Urgent)**  
**If** (a **AND** b **AND** c) is true (service failure, business impact, no workaround):  
- Assign **P0**.  
- **Exception**: If **e** (executive sender) is also true, **P1** may override **P0** (see H05, H11).  
- **Unresolved Conflict**: Some cases (H05, H11) suggest **e** can override **a, b, c**; others (H06, H17) confirm **a, b, c** triggers **P0** regardless of **e**.  

---

### **Condition 2: P1**  
**If** any of the following is true:  
- (b **AND** c) (business impact + no workaround)  
- (d **AND** e) (deadline + executive sender)  
- (d **AND** f) (deadline + urgent request)  
- Assign **P1**.  
- **Exception**: If **a, b, c** are also true, **P0** takes precedence (see H06, H17).  

---

### **Condition 3: P2**  
**If** any of the following is true:  
- e (executive sender)  
- f (explicit urgent request)  
- Assign **P2**.  
- **Exception**: If **d** (deadline) or **a, b, c** (service failure, business impact, no workaround) is also true, **P1** or **P0** may override (see H08, H13, H14).  

---

### **Default: P3**  
If none of the above conditions are met, assign **P3**.  

---

## **Unresolved Conflicts**  
1. **P0 vs. Executive Sender (e)**:  
   - **H06** confirms **a, b, c** → **P0** even if **e** is true.  
   - **H05, H11** suggest **e** may override **a, b, c** to trigger **P1**.  

2. **Deadline (d) vs. P0**:  
   - **H15, H17** indicate **d + c** or **d + f** can trigger **P0** even if **a, b** are false.  
   - **H16** implies **d + b** may only trigger **P1** if **a** is false.  

3. **Urgency (f) vs. P0/P1**:  
   - **H13, H14** show **f** alone or with **a, b** can trigger **P1** or **P0**.  
   - **H19** clarifies **f** alone is insufficient for **P2** unless higher conditions are unmet.  

---

## **Instance-Specific Guidance**  
- **Prioritize P0** only when **a, b, c** are all true (service failure, business impact, no workaround).  
- **Executive sender (e)** or **urgent request (f)** alone triggers **P2**, but **d** (deadline) or **a, b, c** may override.  
- **Deadlines (d)** can escalate to **P0** or **P1** depending on context (e.g., **d + c** or **d + f**).  
- **Re-evaluate condition hierarchy** if **e** or **d** appears to override **a, b, c**.  

---

## **Example**  
**Email**: "Service failure (a), business blocked (b), no workaround (c), and deadline by 10/10 (d)."  
- **Condition 1** is true (**a, b, c**) → **P0**.  
- **Condition 2** is also true (**d + b**) → **P1** would override **P0**?  
  - **Conflict**: H06 says **a, b, c** → **P0**; H15 suggests **d + c** → **P0**.  
  - **Resolution**: Use **P0** unless **e** is true (see H05, H11).  

---

## **Key Takeaways**  
- **P0** requires **a, b, c** (service failure, business impact, no workaround).  
- **P1** is triggered by **b + c**, **d + e**, or **d + f**.  
- **P2** applies to **e** or **f** alone, but **P0/P1** may override.  
- **P3** is the fallback.  
- **Unresolved conflicts** require further testing to clarify hierarchy between **e/d** and **a/b/c**.