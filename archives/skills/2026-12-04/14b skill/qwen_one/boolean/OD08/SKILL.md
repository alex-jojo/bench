

### Skill: Promotion Application Logic

**Rule 1 (Highest Priority):**  
If the merchandise subtotal **before discounts and excluding shipping is at least CNY 200** (`d`), apply **"Free shipping"**.  
- **Supporting Trajectories:** H03, H06, H14, H19.  
- **Counterexample:** H18 (subtotal < 200, "CNY 20 off" applied) → Rule 1 does not apply here.  

**Rule 2 (Next Priority):**  
If the customer is a **first-time order** (`a`) **and** placed via the **app** (`c`), apply **"CNY 20 off"**.  
- **Supporting Trajectories:** H05, H13 (but H13 contradicts this).  
- **Counterexample:** H13 (a and c true, but "No promotion" applied) → Rule 2 may be overridden by Rule 3.  

**Rule 3 (Lower Priority):**  
If the customer is a **Member** (`b`) **and** the order was placed on **Saturday/Sunday** (`f`), apply **"Double points"**.  
- **Supporting Trajectories:** H07 (incorrect submission of "Double points" suggests this might not be the correct rule).  
- **Counterexample:** H18 (b and f true, but "CNY 20 off" applied) → Rule 3 likely incorrect.  

**Default:**  
If none of the above conditions are met, apply **"No promotion"**.  
- **Supporting Trajectories:** H13, H16, H17, H20.  

---

### Unresolved Alternatives:  
- **Rule 2 vs. Rule 1:** H13 contradicts Rule 2 (a and c true, but "No promotion" applied). This suggests Rule 1 (d) might take precedence over Rule 2, but H13's d is false.  
- **Rule 3 vs. Rule 1/2:** H18 (b and f true) applies "CNY 20 off" instead of "Double points," indicating Rule 3 may not be valid.  

**Instance-Specific Guidance:**  
- Prioritize **Rule 1 (d → Free shipping)** as the most consistently applied.  
- For **CNY 20 off**, consider **a AND c** (first-time app order) but verify against exceptions like H13.  
- Rule 3 (b AND f → Double points) appears invalid based on feedback.