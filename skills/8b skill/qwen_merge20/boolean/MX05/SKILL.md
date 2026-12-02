

```markdown
## Skill: Determine email priority based on the following ordered conditions:

1. **Condition 1**: If (a OR b OR c OR f) is true → **P0**  
   - *Explanation*: Service failure (a), customer impact (b), no workaround (c), or explicit urgent request (f) trigger the highest priority.  
   - *Unresolved*: Conflicts arise if f is present but other conditions (a/b/c) are false.  

2. **Condition 2**: If (d OR e) is true → **P1**  
   - *Explanation*: A deadline (d) or executive sender (e) elevates priority to P1, even if other conditions are absent.  
   - *Unresolved*: Deadlines (d) alone may not always override other factors (e.g., no urgency).  

3. **Default**: If none of the above → **P3**  
   - *Explanation*: No critical factors detected; default to the lowest priority.  

**Instance-Specific Guidance**:  
- **P0** is prioritized for service failures, business impact, no workaround, or explicit urgency.  
- **P1** applies when deadlines or executives are involved, even without urgency.  
- **P3** is used when no conditions are met, including no deadlines, executives, or urgent requests.  

**Unresolved Alternatives**:  
- **Condition 1 vs. Condition 2**: If f (urgent request) is present, it overrides lower-priority conditions (e.g., d or e).  
- **Deadline vs. Executive**: Deadlines (d) and executives (e) may interact ambiguously; further data is needed to clarify their hierarchy.  
- **Service Failure + Deadline**: If a service failure (a) and deadline (d) coexist, P0 is prioritized over P1.  

**Label Mapping**:  
- **P0** for (a, b, c, or f)  
- **P1** for (d or e)  
- **P3** otherwise  
```