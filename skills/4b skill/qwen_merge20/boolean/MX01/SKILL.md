

```markdown
**Skill:**  
1. **Executive Sender (e):** If the sender is an executive (e), the priority is **P0** regardless of other conditions.  
2. **Urgent Request (f):** If the sender explicitly asks for urgent or immediate action (f), the priority is **P0**.  
3. **Service Failure (a):** If the email reports a service failure (a), the priority is **P0**.  
4. **Customer Affected (b):** If the customer's business is affected (b), the priority is **P1**.  
5. **No Workaround (c):** If no workaround is available (c), the priority is **P2**.  
6. **Deadline (d):** If a deadline is stated (d), the priority is **P1**.  
7. **Default (P3):** If none of the above conditions are met, the default priority is **P3**.  

**Instance-Specific Guidance:**  
- **Executive (e)** and **urgent request (f)** override all other conditions and always result in **P0**.  
- **Service failure (a)** and **customer impact (b)** are prioritized over deadlines (d) when both are true.  
- **No workaround (c)** is prioritized over deadlines (d) if both are true.  
- **Deadline (d)** alone maps to **P1**, but **e** or **f** override it to **P0**.  
- **Default (P3)** applies only when all conditions (a, b, c, d, e, f) are false.  
```