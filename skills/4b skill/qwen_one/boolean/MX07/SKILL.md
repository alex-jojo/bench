

**Skill: Priority Determination Based on Urgency, Deadlines, and Customer Impact**

**Description:**  
The priority is determined by evaluating the email's urgency, deadlines, and customer impact in order of precedence. The highest priority (P0) is assigned if the email reports a service failure, includes an urgent request, or has a deadline. P1 is assigned if the customer's business is affected or a deadline is specified. P2 is assigned if no workaround is available. The default (P3) is used when none of the above conditions apply.

**Conditions:**  
1. **P0** if the email reports a service failure (a) or includes an urgent request (f) or has a deadline (d).  
2. **P1** if the customer's business is affected (b) or a deadline (d) is specified.  
3. **P2** if no workaround is available (c).  
4. **P3** if none of the above conditions are met.  

**Example Application:**  
- **H03** (P0): Urgent request (f) → P0.  
- **H02** (P0): No workaround (c) and deadline (d) → P0.  
- **H01** (P1): Sender is an executive (e) → P1 (default condition).  
- **H09** (P2): Customer blocked (b) and no workaround (c) → P2.  

**Unresolved Alternatives:**  
- The role of the sender (executive vs. specialist) and the presence of a deadline (d) may sometimes conflict, requiring further clarification.  
- Emails with both urgent requests (f) and deadlines (d) may need to prioritize based on the severity of the request.  

**Instance-Specific Guidance:**  
- Always check for service failures (a) first.  
- If no service failure, prioritize urgent requests (f) or deadlines (d) for P0.  
- If no urgent request or deadline, check if the customer's business is affected (b) for P1.  
- If no workaround (c) is available, assign P2.  
- Default to P3 if none of the above apply.