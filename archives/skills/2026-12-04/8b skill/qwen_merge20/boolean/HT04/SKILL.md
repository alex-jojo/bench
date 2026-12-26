

```markdown
## Decision Procedure for Hotel Selection

**Priority Order**: Evaluate conditions in the order `a` > `b` > `c`. If all are false, use the default.

### Condition `a` (Meeting before 09:00 on day after check-in):
- **Mapping**: Hechuan Hotel (supported by H06, H07, H19).  
- **Conflict**: Conflicting evidence (H08, H16, H09 suggest Songting; H17 suggests Yunbo).  
- **Guidance**: Prioritize `a` over other conditions. If `a` is true, select **Hechuan Hotel** unless overridden by explicit feedback (e.g., H09 rules out Songting for `a`).

### Condition `b` (Train arrival):
- **Mapping**: Qinglan Hotel (H02), Songting Hotel (H03), or Hechuan Hotel (H18).  
- **Conflict**: No consistent mapping; depends on additional factors (e.g., `e` = first visit).  
- **Guidance**: If `b` is true and `a` is false, use **Qinglan Hotel** (default per H02) unless overridden by other conditions (e.g., H01 maps to Yunbo when `e` = true).

### Condition `c` (Three consecutive nights):
- **Mapping**: Hechuan Hotel (H11), but feedback rules this out (H11).  
- **Conflict**: No clear mapping; may depend on `d` (arrival time).  
- **Guidance**: If `c` is true and `a`/`b` are false, select **Hechuan Hotel** unless `d` = true (see H11).

### Default (All `a`, `b`, `c` false):
- **Mapping**: Qinglan Hotel (H10), Hechuan Hotel (H12), or Songting Hotel (H20).  
- **Conflict**: No consensus; depends on `e` or `f` (e.g., H10 uses default for flight arrival).  
- **Guidance**: Use **Qinglan Hotel** as default unless feedback rules it out (e.g., H10 confirms Qinglan for default).  

### Unresolved Conflicts:
- **Condition `a`**: Conflicting mappings (Hechuan vs. Songting).  
- **Condition `b`**: No consistent hotel mapping.  
- **Default**: Inconsistent default hotels (Qinglan, Hechuan, Songting).  

**Instance-Specific Guidance**:  
- Always prioritize `a` > `b` > `c`.  
- If `a` is true, select **Hechuan Hotel** unless feedback explicitly rules it out.  
- For `b`, use **Qinglan Hotel** as default unless `e` = true (H01 maps to Yunbo).  
- For default, use **Qinglan Hotel** unless feedback contradicts (e.g., H12 uses Hechuan).  
```