

**Skill:**  
If the email reports a service failure (a) or the customer's business is affected (b), the priority is **P0**. If no workaround is available (c), the priority is **P0**. If a deadline (d) is stated, the priority is **P0**. If the sender is an executive (e), the priority is **P2**. If the sender explicitly requests urgent action (f), the priority is **P0**. If none of these conditions apply, the priority defaults to **P3**.  

**Instance-Specific Guidance:**  
- **P0** applies if a, b, c, d, or f are true.  
- **P2** applies if e is true and no other conditions are met.  
- **P3** is the default when none of the above conditions are true.  

**Unresolved Alternative:**  
The priority for a service failure (a) may depend on the customer's impact (b) or the presence of a workaround (c). If the customer is unaffected (b is false) and no workaround is available (c is true), the priority is **P2**.  

**Markdown Skill:**  
- **P0**: a, b, c, d, or f are true.  
- **P2**: e is true and no other conditions are met.  
- **P3**: All conditions (a, b, c, d, e, f) are false.