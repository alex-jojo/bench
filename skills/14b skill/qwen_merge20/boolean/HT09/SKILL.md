

# Decision Procedure for Hotel Selection

## Ordered Conditions and Hotel Mapping

Evaluate the following conditions in sequence. The first true condition determines the hotel selection. If all are false, use the default.

1. **Condition a (Meeting starts before 09:00)**  
   - **Hotel:** **Songting Hotel**  
   - *Priority*: Highest. Overrides other conditions if true.  
   - *Evidence*: Confirmed in H02, H11, H13 (correct label when a is true). Conflicts with H07/H17 (Yunbo Hotel) resolved by feedback indicating **Songting** is correct under a.

2. **Condition d (Arrival at or after 22:00 on check-in date)**  
   - **Hotel:** **Hechuan Hotel**  
   - *Evidence*: H05 (Songting) vs. H20 (Hechuan) resolved by H20's feedback confirming **Hechuan** when d is true.

3. **Condition e (First visit to destination)**  
   - **Hotel:** **Yunbo Hotel**  
   - *Evidence*: H19 (e → Yunbo) and H12 (e + b → Yunbo). Conflicts with H01 (e + b → Qinglan) resolved by H19's direct mapping.

4. **Condition c AND f (3+ nights AND ≥2 travelers)**  
   - **Hotel:** **Hechuan Hotel**  
   - *Evidence*: H08, H18 (c + f → Hechuan). Overrules other conditions if true.

5. **Default (All conditions false)**  
   - **Hotel:** **Qinglan Hotel**  
   - *Evidence*: Default in H01, H04, H06 (used when no conditions apply).

---

## Unresolved Conflicts and Guidance

- **Condition a vs. d/e**: Feedback (H13, H15) confirms **a takes precedence** over d/e when true.  
- **Condition d vs. e**: H20 (d → Hechuan) overrides H05 (d → Songting).  
- **Condition e vs. c/f**: H19 (e → Yunbo) and H08 (c/f → Hechuan) are independent; evaluate in order.  
- **Condition c/f**: Confirmed in H08 and H18 as Hechuan Hotel.  

---

## Final Rule

**If a is true → Songting Hotel**  
**Else if d is true → Hechuan Hotel**  
**Else if e is true → Yunbo Hotel**  
**Else if c AND f are true → Hechuan Hotel**  
**Else → Qinglan Hotel**  

This resolves conflicting mappings by prioritizing the most consistently supported conditions and resolving ambiguities via feedback.