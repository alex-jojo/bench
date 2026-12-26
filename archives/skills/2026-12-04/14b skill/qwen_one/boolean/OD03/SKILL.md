

### Skill for Promotion Application

**Priority Conditions for Promotion Application:**

1. **Double points**:  
   - **Condition**: First order (a) AND Membership is "Member" (b) AND Order placed via app (c) AND Order includes store-brand item (e).  
   - **Supporting Trajectories**:  
     - H01 (Correct: "Double points")  
     - H04 (Incorrect: "Double points" submitted but incorrect due to "Regular customer" status)  
     - H12 (Correct: "CNY 20 off" when e is false, showing this condition is checked first).

2. **CNY 20 off**:  
   - **Condition**: First order (a) AND Membership is "Member" (b) AND Order placed via app (c) AND Order does **not** include store-brand item (¬e).  
   - **Supporting Trajectory**:  
     - H12 (Correct: "CNY 20 off" when e is false).

3. **Free shipping**:  
   - **Condition**: Order placed on Saturday/Sunday (f) **or** (Merchandise subtotal ≥ CNY 200 (d) AND Order includes store-brand item (e)).  
   - **Supporting Trajectories**:  
     - H02, H06, H08, H11, H15, H17, H20 (Correct: "Free shipping" when f or (d ∧ e) are true).  
     - H03 (Incorrect: "No promotion" submitted but correct, indicating that (d ∧ e) alone may not trigger free shipping if other conditions are unmet).

4. **Default (No promotion)**:  
   - Applied if none of the above conditions are met.  
   - **Supporting Trajectories**:  
     - H03, H18 (Correct: "No promotion" when conditions for other promotions are unmet).

---

### Unresolved Alternatives:
- **Conflict in Free Shipping Conditions**:  
  - H03 (d ∧ e true but "No promotion" correct) and H08 (d ∧ e true but "Free shipping" correct) suggest that the presence of **other factors** (e.g., membership status, order channel, or order day) might influence the outcome. However, the task constraints require each fact (a–f) to be used exactly once across the three conditions, so further refinement is needed to reconcile this discrepancy.  
  - **Possible Resolution**: If the order is placed on Saturday (f), free shipping takes precedence over (d ∧ e), even if (d ∧ e) is true. This would explain H03 (f false, so (d ∧ e) is evaluated but overridden by other conditions). However, this hypothesis requires validation with additional data.

---

### Instance-Specific Guidance:
- **Prioritize conditions in the order**:  
  1. Check for **Double points** (a ∧ b ∧ c ∧ e).  
  2. If not, check for **CNY 20 off** (a ∧ b ∧ c ∧ ¬e).  
  3. If not, check for **Free shipping** (f ∨ (d ∧ e)).  
  4. If none, apply **No promotion**.  
- **Note**: The presence of **Saturday/Sunday (f)** may override (d ∧ e) for free shipping, but this requires further confirmation.