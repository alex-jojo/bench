

```markdown
## Skill: Priority Determination Based on Email Content

**Conditions in Order:**
1. **(a AND b) OR c** → If true, **P0** (Service failure, customer impact, or no workaround).  
2. **d** → If true, **P1** (Deadline).  
3. **e OR f** → If true, **P2** (Executive sender or urgent request).  
**Default**: **P3** (No critical factors).  

**Instance-Specific Guidance:**  
- **P0** takes precedence for service failures (a) or no workaround (c), even if deadlines (d) or urgency (f) are present.  
- **P1** applies to deadlines (d) if earlier conditions are false.  
- **P2** is for executives (e) or explicit urgency (f), but **P0** overrides **P2** if (a AND b) OR c is true.  
- **P3** is the fallback if none of the above apply.  

**Unresolved Alternatives:**  
- **Urgent requests (f)** may sometimes map to **P0** (e.g., H03), but this conflicts with the current condition-to-priority mapping. Further clarification is needed.  
- **Executive senders (e)** might influence priority independently, but **P0** or **P1** takes precedence if other conditions are met.  
- **Deadlines (d)** could be interpreted differently (e.g., non-urgent vs. critical), but the policy treats all stated deadlines as **P1**.  

**Example Application:**  
- If an email reports a service failure (a) and customer impact (b), **P0** is assigned.  
- If a deadline (d) is present without (a AND b) OR c, **P1** is assigned.  
- If an executive (e) or urgent request (f) is present and no earlier conditions are met, **P2** is assigned.  
- If none of the above apply, **P3** is the default.  
```