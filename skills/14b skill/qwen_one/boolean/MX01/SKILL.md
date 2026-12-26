

### Skill: Determine Email Priority Based on Urgency and Impact

**Priority Rules:**

1. **P0 (Most Urgent):**  
   - When the **customer's business is affected** (`b = true`) **and** the **sender explicitly requests urgent action** (`f = true`).  
   - OR when the **sender is an executive** (`e = true`) **and** the **email states a deadline** (`d = true`) **or** the **sender explicitly requests urgent action** (`f = true`).  
   - **Example:** H03 (b=1, f=1), H09 (b=1, f=1), H15 (e=1, d=1, f=1).  

2. **P1 (High Urgency):**  
   - When the **customer's business is affected** (`b = true`) **and** the **email states a deadline** (`d = true`).  
   - OR when the **sender is an executive** (`e = true`) **and** the **customer's business is affected** (`b = true`) **but no urgent request** (`f = false`).  
   - **Example:** H11 (a=1, b=1, d=1, e=1), H17 (a=1, b=1, f=1, d=0).  

3. **P2 (Moderate Urgency):**  
   - When the **customer's business is affected** (`b = true`) **and** the **email states a deadline** (`d = true`) **but no workaround** (`c = true`).  
   - OR when **no workaround** (`c = true`) **and** the **customer's business is not affected** (`b = false`).  
   - **Example:** H05 (c=1, d=1, b=0), H19 (c=1, d=0, b=0).  

4. **Default: P3 (Low Urgency):**  
   - When **none of the above conditions are met**.  
   - **Example:** H07 (a=1, b=1, c=1, d=0, f=0), H13 (a=1, b=1, c=1, d=0, f=1).  

**Unresolved Alternatives:**  
- Cases involving **executives with deadlines but no urgent request** (e.g., H11) or **non-executives with deadlines and urgency** (e.g., H10) may require further clarification on how executive status interacts with deadlines.  
- The role of **service failures** (`a`) in P1/P2 assignments is ambiguous and may need explicit rules.  

**Guidance for Future Cases:**  
- Prioritize **urgency flags** (`f`) and **customer impact** (`b`) first.  
- Use **deadlines** (`d`) as secondary indicators, especially when combined with `b`.  
- Treat **executive senders** (`e`) as a tiebreaker for urgency but not a standalone trigger for P0 unless paired with `d` or `f`.