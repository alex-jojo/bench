

### Skill for Priority Assignment

**Skill:**  
Prioritize emails based on the severity of the issue and urgency, with the following hierarchy:  
1. **P0** if the email reports a service failure (**a**) **and** the customer's business is affected (**b**) **and** no workaround is available (**c**) **and** the sender explicitly asks for urgent action (**f**).  
2. **P1** if a deadline (**d**) is stated or the sender explicitly asks for urgent action (**f**), but the conditions for **P0** are not met.  
3. **P2** if the sender is an executive (**e**) but none of the above conditions apply.  
4. **P3** as the default when none of the above conditions are met.  

**Instance-Specific Guidance:**  
- **P0** is reserved for critical failures with no workaround and urgent requests.  
- **P1** covers deadlines or urgent requests without full P0 criteria.  
- **P2** applies to executive-level communication without P0/P1 triggers.  
- **P3** is used for non-critical issues with no urgency or deadlines.  

**Unresolved Alternatives:**  
- Ambiguity in cases where multiple conditions overlap (e.g., a deadline and urgent request).  
- Conflicts in prioritization when both **e** (executive) and **f** (urgent) are present.  
- Variability in interpreting "urgent" vs. "usual schedule" in emails.  

This skill aligns with the observed patterns in the historical submissions, ensuring consistent prioritization based on criticality and urgency.