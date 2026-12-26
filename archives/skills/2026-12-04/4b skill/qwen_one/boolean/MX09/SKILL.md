

### Skill: Determining Email Priority Based on Key Factors

**Rule:**  
The priority is determined by evaluating the email's content against the following conditions in order:  
1. **Service Failure (a)**: If the service is failing, the priority is **P0**.  
2. **Customer Affected (b)**: If the customer's business is blocked or affected, the priority is **P1**.  
3. **No Workaround (c)**: If no workaround is available, the priority is **P2**.  
4. **Deadline (d)**: If a deadline is explicitly stated, the priority is **P0**.  
5. **Executive Sender (e)**: If the sender is an executive, the priority is **P0**.  
6. **Urgent Request (f)**: If the sender explicitly asks for urgent action, the priority is **P1**.  

**Default:** If none of the above conditions apply, the priority is **P3**.  

**Key Observations:**  
- **Service failure (a)** and **deadline (d)** are strong indicators of **P0** when the customer is unaffected.  
- **Customer affected (b)** or **urgent request (f)** typically escalate to **P1**.  
- **No workaround (c)** or **executive sender (e)** may override other factors but are not standalone triggers for **P0**.  
- **P3** is assigned when the email lacks urgency, no critical issues, and no deadlines.  

**Unresolved Alternatives:**  
- If a service failure (a) occurs but the customer is affected (b), the priority may still be **P3** depending on the context.  
- Urgent requests (f) from non-executives may not always trigger **P1** if other factors (e.g., no deadline) are absent.  

**Example Application:**  
- **H09**: Service failure (a) and customer blocked (b) → **P3** (customer affected overrides service failure).  
- **H17**: Deadline (d) and urgent request (f) → **P2** (deadline and urgency do not trigger P0).  
- **H01**: Executive sender (e) → **P0** (executive status overrides other factors).  

This skill balances urgency, impact, and organizational hierarchy to assign priorities consistently.