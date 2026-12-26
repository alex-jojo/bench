

# Email Priority Decision Procedure

**Ordered Conditions and Priority Mapping**  
Evaluate the following conditions in sequence. The first true condition determines the priority. If none apply, default to **P3**.

1. **Condition 1 (P0):**  
   - **(a)** Service failure is reported.  
   - **OR** (d AND c): Deadline is stated **and** no workaround is available.  
   - *Exception:* If (d AND c) is true but (a) is false, prioritize **P0** over lower conditions (H06).  

2. **Condition 2 (P1):**  
   - **(b AND c):** Customer's business is affected **and** no workaround is available.  
   - **OR** (d): Deadline is stated (regardless of other factors).  

3. **Condition 3 (P2):**  
   - **(e AND f):** Executive sender **and** explicit urgent/immediate action request.  

**Default (P3):**  
- If none of the above conditions are met.  

---

## **Guidance and Resolved Conflicts**  
- **(a OR d AND c) > (b AND c OR d):**  
  If a deadline with no workaround (d AND c) is present and service failure (a) is absent, prioritize **P0** (H06). This overrides H04’s P1 mapping for (d AND c).  

- **(e AND f) > (d OR b AND c):**  
  An executive requesting urgency (e AND f) triggers **P2**, even if a deadline (d) or business impact (b AND c) is present (H02, H13).  

- **(b AND c) > (d):**  
  If customer impact with no workaround (b AND c) is true, it triggers **P1** even if a deadline (d) is also true (H05, H18).  

- **(e) alone does not trigger P1:**  
  If (e) is true but (a, b, c, d, f) are false, the default **P3** applies (H15).  

---

## **Unresolved Alternatives**  
- **(d) alone:** Does a stated deadline (d) without (b, c, a) justify **P1** or **P3**?  
- **(f) alone:** Does an urgent request (f) without (e, a, b, c) justify **P2** or **P3**?  
- **(e AND f) vs. (a):** If (a) and (e AND f) are both true, does **P0** override **P2**?  

---

**Example:**  
- **Input:** a = true → **P0**  
- **Input:** b = true AND c = true → **P1**  
- **Input:** e = true AND f = true → **P2**  
- **Input:** d = true AND c = true AND a = false → **P0** (H06)  
- **Input:** d = true AND e = true AND f = false → **P1** (H14)  

**Trajectory Support:** H01–H20.