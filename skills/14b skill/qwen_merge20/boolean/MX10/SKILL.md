

# Priority Decision Procedure for Email Triage

## **Ordered Conditions & Default**
Evaluate conditions in this **strict order**. Use the first true condition; if all are false, use the **default** (P3).

1. **Service Failure (a)**  
   - If `a` is **true**, assign **P0** (highest urgency).  
   - *Reason:* A service failure directly impacts critical operations and overrides other factors.  

2. **Customer Impact + No Workaround (b ∧ c)**  
   - If `b` (customer business affected) and `c` (no workaround) are both **true**, assign **P1**.  
   - *Reason:* Critical business disruption with no resolution path requires immediate attention.  

3. **Deadline + Executive Sender (d ∧ e)**  
   - If `d` (deadline) and `e` (executive sender) are both **true**, assign **P1**.  
   - *Reason:* Executive urgency combined with a deadline demands priority, even if service failure is absent.  

4. **Urgent Request (f)**  
   - If `f` (explicit urgent request) is **true**, assign **P2**.  
   - *Reason:* A direct request for action, though less urgent than service failure or deadline-executive pairs.  

5. **Default**  
   - If **none** of the above conditions are met, assign **P3** (lowest urgency).  

---

## **Key Exceptions & Unresolved Ambiguities**
- **Service Failure (a) Takes Precedence:**  
  Even if `b ∧ c` or `d ∧ e` are true, **a = true** always triggers **P0** (e.g., H07, H18).  
- **Deadline + Urgent Request (d ∧ f):**  
  Conflicting guidance exists. Some sources (e.g., H02) suggest `d ∧ f` → **P0**, while others (e.g., H08) assign **P1**. This ambiguity requires further validation.  
- **Executive Urgency (e) vs. Customer Impact (b):**  
  If `e` and `f` are true without a deadline (`d`), it may trigger **P2** (H15). However, if `b` and `c` are also true, some cases (e.g., H17) assign **P2** instead of **P1**, contradicting the explicit condition structure.  

---

## **Instance-Specific Guidance**
- **Always prioritize `a` (service failure) first.**  
- **Avoid assuming urgency from `f` (urgent request) alone** unless deadlines or executive involvement are absent.  
- **Deadline (d) and executive sender (e) together** (Condition 3) may override `b ∧ c` (Condition 2), depending on context (H17).  

---

## **Example Evaluations**
- **Case 1:** `a = true` → **P0** (e.g., H07).  
- **Case 2:** `b = true, c = true, a = false` → **P1** (e.g., H03).  
- **Case 3:** `d = true, e = true, a = false` → **P1** (e.g., H15).  
- **Case 4:** `f = true, a = false, d = false` → **P2** (e.g., H12).  
- **Case 5:** All conditions false → **P3** (e.g., H09).  

---

## **Unresolved Alternatives**
- **Deadline + Urgent Request (d ∧ f):** Should this map to **P0** or **P1**?  
- **Executive Urgency (e) vs. Customer Impact (b):** Does `e` + `f` override `b` + `c`?  
- **Workaround Availability (c):** Does `c = false` (workaround exists) negate `a` or `b`? (H13 contradicts this.)  

---

**Final Note:** This procedure balances explicit rules from the sources while acknowledging unresolved conflicts. Further validation is needed to resolve ambiguities in deadline-urgent request and executive-customer impact interactions.