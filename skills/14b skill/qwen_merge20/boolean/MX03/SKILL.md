

# Priority Decision Procedure

**Key Conditions and Priority Mapping:**

1. **P0 (Most Urgent):**
   - **If** the sender is an executive **AND** explicitly requests urgent/immediate action:  
     `e AND f → P0`  
     *(Overrides all other conditions, per H03, H16, H19)*  
   - **If** a service failure **AND** a deadline is stated:  
     `a AND d → P0`  
     *(H20; even if other conditions are true)*  
   - **If** no workaround **AND** a deadline is stated:  
     `c AND d → P0`  
     *(H06; overrides lower conditions)*  

2. **P1 (High Urgency):**
   - **If** (e OR f) **AND** (b OR c) is true:  
     `(e OR f) AND (b OR c) → P1`  
     *(H12; e.g., executive + business impact, or urgent request + no workaround)*  
   - **If** a deadline **AND** urgent request:  
     `d AND f → P1`  
     *(H17; e.g., deadline + urgency, but not executive)*  
   - **If** (b OR c) is true (without higher conditions):  
     `b OR c → P1`  
     *(H14; e.g., business impact or no workaround, but no urgency or deadline)*  

3. **P2 (Moderate Urgency):**
   - **If** a deadline **AND** sender is an executive:  
     `d AND e → P2`  
     *(H14; e.g., executive + deadline, but no urgency or business impact)*  

4. **P3 (Default):**  
   - If none of the above conditions are met.  

---

**Unresolved Conflicts & Notes:**  
- **H13** contradicts the assumption that `a AND b AND c` (service failure, business impact, no workaround) → P0, as it was labeled **P2** when `d` (deadline) was also true. This suggests `d` may override `a, b, c` in some contexts.  
- **H08** shows `a, b, c, d, f` → P1, not P0, implying deadlines (`d`) may reduce priority when combined with urgency (`f`).  
- **H18** indicates `c` (no workaround) alone → P2 unless higher conditions are met.  

**Future Guidance:**  
- Test scenarios where `a, b, c` and `d` co-occur to clarify priority hierarchy.  
- Confirm if `d` alone (without urgency or executive) maps to **P2** (as in H15) or **P1**.  
- Validate if `e AND f` universally overrides all other conditions (H03, H16, H19).  

**Default Rule:**  
If all conditions are false, assign **P3**.