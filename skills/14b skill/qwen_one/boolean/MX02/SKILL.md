

### Reusable Skill for Priority Assignment

**Rule:**  
- **P0** if the email indicates a service failure (a), a deadline (d), and either the customer's business is affected (b) or the sender is an executive (e).  
- **P1** if the email indicates a service failure (a), a deadline (d), and urgent action is explicitly requested (f), but neither the customer's business is affected (b) nor the sender is an executive (e).  
- **Default to P2** if none of the above conditions are met, unless a deadline (d) and service failure (a) are present with no urgent action (f), in which case **P2** is also applied.  

**Supporting Trajectory IDs:**  
- **H11** (a, b, d, f → P0)  
- **H15** (a, d, e → P0)  
- **H05** (a, d, f → P1)  
- **H03** (a, d, e → P1)  
- **H17** (a, d, f, b → P3)  

**Unresolved Alternatives:**  
- The presence of a deadline (d) and service failure (a) without urgent action (f) or affected customer (b) may still warrant P2, but the exact boundary between P1 and P2 in such cases is ambiguous.  
- Emails with a service failure (a), deadline (d), and urgent action (f) but no executive (e) or affected customer (b) may require further clarification to distinguish between P1 and P2.