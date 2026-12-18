

```markdown
## Skill: Email Priority Decision Procedure

### Conditions and Priority Mapping
1. **Condition 1**: `(a OR b OR c)`  
   - **Priority**: **P0**  
   - **Explanation**: Service failure, customer impact, or no workaround triggers the highest priority.  
   - **Unresolved**: Conflicts arise if `f` (urgent request) is true but not included in this condition.  

2. **Condition 2**: `(d OR e OR f)`  
   - **Priority**: **P1**  
   - **Explanation**: Deadline, executive sender, or explicit urgency elevates priority.  
   - **Unresolved**: Overlaps with `f` (urgent request) in Condition 1; if `f` is true, it should override Condition 2.  

3. **Condition 3**: `(e AND b) OR (d AND c)`  
   - **Priority**: **P2**  
   - **Explanation**: Executive sender + customer impact or deadline + no workaround triggers mid-priority.  
   - **Unresolved**: Conflicts with Condition 2 if `d` or `e` are true.  

### Default
- **Priority**: **P3** (if all conditions are false).  

### Instance-Specific Guidance
- **Priority P0** is assigned if **a**, **b**, or **c** is true, even if other conditions (e.g., `f`) are also present.  
- **Priority P1** applies if **d**, **e**, or **f** is true, but **P0** takes precedence if Condition 1 is true.  
- **Priority P2** is used for combinations like **e + b** or **d + c**, unless Condition 1 or 2 is true.  
- **Unresolved Conflicts**:  
  - **`f` (urgent request)**: Conflicts with Condition 1 and 2. If `f` is true, it should override Condition 2 but not Condition 1.  
  - **`d` (deadline)**: May trigger P1, but overlaps with Condition 3 (e.g., `d + c`).  
  - **Executive sender (`e`)**: Overrides P3 but may conflict with Condition 2.  

### Example Scenarios
- **Email with `a = true`**: → **P0** (service failure).  
- **Email with `f = true`**: → **P0** (urgent request).  
- **Email with `d = true` and `e = true`**: → **P1** (deadline + executive).  
- **Email with `e = true` and `b = true`**: → **P2** (executive + customer impact).  
- **Email with `d = true` and `c = true`**: → **P2** (deadline + no workaround).  
- **Email with no conditions met**: → **P3** (default).  

### Resolved Alternatives
- **P0** is the highest priority for critical issues (a, b, c, f).  
- **P1** is for deadlines, executives, or urgency (d, e, f) unless overridden.  
- **P2** is for specific combinations (e + b, d + c) when lower conditions are false.  
- **P3** is the default for non-urgent, non-critical emails.  

### Unresolved Alternatives
- **`f` (urgent request)**: Should it always override Condition 2 (d, e, f) or only Condition 1 (a, b, c)?  
- **`d` (deadline)**: Does it trigger P1 independently or only in combination with other factors?  
- **Executive sender (`e`)**: Does it independently trigger P1 or only in specific combinations?  

### Final Note
This skill prioritizes critical issues (a, b, c) first, followed by urgency (f), deadlines (d), and executive involvement (e). Conflicts are resolved by the first true condition, with exceptions noted for unresolved ambiguities.  
```