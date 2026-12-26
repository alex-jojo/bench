

```markdown
## Skill: Email Priority Decision Procedure

**Priority Rules (Ordered):**
1. **P0** if:  
   `(a OR b OR c) AND (d OR e OR f)`  
   *Service failure, customer impact, or no workaround + deadline, executive, or urgent request*  
   **Exception:** If `f` (urgent request) is explicitly stated, it overrides other conditions (e.g., `d` or `e`).  

2. **P1** if:  
   `(b OR c) AND (d OR e)`  
   *Customer impact or no workaround + deadline or executive*  
   **Exception:** If `a` (service failure) is true, it overrides this condition (see H12).  

3. **P2** if:  
   `(d OR e)`  
   *Deadline or executive sender*  
   **Exception:** If `f` (urgent request) is true, it overrides this condition (see H07).  

**Default:**  
**P3** if none of the above conditions are met.  

---

**Instance-Specific Guidance:**  
- **Executive senders (e):**  
  - Trigger **P2** unless overridden by `a` (service failure), `b` (customer impact), or `f` (urgent request).  
  - Example: H08 (e = true, a = false → P0) vs. H04 (e = true, a = false, b = true → P0 overridden by feedback).  

- **Deadline (d):**  
  - Triggers **P2** unless overridden by `a`, `b`, or `f`.  
  - Example: H04 (d = true, b = true → P0 overridden by feedback).  

- **Urgent request (f):**  
  - Triggers **P0** unless overridden by `a` (service failure).  
  - Example: H07 (f = true, d = true → P1 due to deadline priority).  

- **No workaround (c):**  
  - Triggers **P0** if combined with `a`, `b`, or `d`/`e`/`f`.  
  - Example: H02 (c = true → P0).  

---

**Unresolved Alternatives:**  
1. **Executive deadlines (e + d):**  
   - Feedback in H04 rules out **P0** for `e + d + b + c`, suggesting a policy nuance (e.g., executives' deadlines are classified as **P1**).  
   - Example: H14 (e + d → P2).  

2. **Deadline proximity (d):**  
   - If `d` is close (e.g., 1 day), it may implicitly trigger `f` (urgent request), overriding default rules.  
   - Example: H04 (d = November 10 → P0 if urgency implied).  

3. **Conflicting Conditions:**  
   - If `a`, `b`, `c`, and `e` are true but `d` and `f` are false, prioritize **P1** (H16).  
   - If `a`, `b`, `c`, and `f` are true, prioritize **P0** (H20).  

---

**Final Decision:**  
Evaluate conditions in order. If any condition is met, assign the corresponding priority. If feedback contradicts the expected outcome, prioritize the feedback (e.g., H04 → **P1** despite condition 1 being true).  
```