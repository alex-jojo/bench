

# Merged Priority Assignment Skill for Email Classification

## **Decision Procedure**
Evaluate the email against the following ordered conditions and use the first true condition. If all are false, use the default **P3**.

### **Condition 1 (P0):**  
`a AND b AND c`  
- **a** = Service failure reported  
- **b** = Customer's business is affected  
- **c** = No workaround is available  
→ **P0** if all three are true.  
→ **Overrides all other conditions**.  
→ **Unresolved Conflict**: Some examples (e.g., H10) suggest executive status (e) or urgency (f) might override this, but most sources (H02, H14, H18) confirm **a ∧ b ∧ c** always → **P0**.

---

### **Condition 2 (P1):**  
`(b OR c) OR d`  
- **b** = Customer's business is affected  
- **c** = No workaround is available  
- **d** = Deadline stated  
→ **P1** if any of these are true.  
→ **Unresolved Conflict**:  
  - H07/H13 suggest **f** (urgent request) alone might → **P0**, but this structure assigns **P2** to **f** (see Condition 3).  
  - H04/H12 indicate **d AND e** might → **P1**, but this is already captured by `(b OR c) OR d`.

---

### **Condition 3 (P2):**  
`e OR f`  
- **e** = Sender is an executive  
- **f** = Urgent/immediate action requested  
→ **P2** if either is true.  
→ **Unresolved Conflict**:  
  - H07/H13 suggest **f** alone might → **P0**, but this structure assigns **P2**.  
  - H10 suggests **e** might override **P0** when **a ∧ b ∧ c** are true (conflicts with H02/H14).

---

### **Default (P3):**  
Used if **none** of the above conditions are true.

---

## **Instance-Specific Guidance**
- **P0** is reserved for **service failure + business impact + no workaround** (`a ∧ b ∧ c`). Do not override this with **e** or **f** unless explicitly stated in the policy (no consensus yet).  
- **P1** applies to **business impact**, **no workaround**, or **deadline**. Avoid using **f** to escalate to **P1** unless **b** or **c** is false.  
- **P2** is for **executives** or **urgent requests** **only if** **a ∧ b ∧ c** is false.  
- **P3** is the fallback for all other cases.

---

## **Unresolved Alternatives**
1. **Does `f` (urgent request) alone → P0?**  
   - **H07/H13** say yes, but **H19/H20** suggest **e OR f** → **P2**.  
   - **Conflict**: No clear rule yet; depends on whether urgency alone overrides service failure conditions.

2. **Does `e` (executive) override `a ∧ b ∧ c`?**  
   - **H10** suggests yes, but **H02/H14** say no.  
   - **Conflict**: Policy ambiguity requires further data.

3. **Does `d` (deadline) alone → P2?**  
   - **H17** says no (requires **b** or **f**).  
   - **H11/H16** suggest **d + c** → **P1**, but **d alone** is unclear.

---

## **Example Workflow**
1. **Email**: "Service failed (a), business is down (b), no workaround (c). Please act now (f)."  
   → **P0** (Condition 1: `a ∧ b ∧ c` is true).  

2. **Email**: "No workaround (c), deadline in 24h (d)."  
   → **P1** (Condition 2: `c OR d` is true).  

3. **Email**: "Urgent request (f), but service is working (¬a), business unaffected (¬b)."  
   → **P2** (Condition 3: `f` is true).  

4. **Email**: "Executive sender (e), no deadline (¬d), business not affected (¬b)."  
   → **P3** (None of the conditions are true).