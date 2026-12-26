

```markdown
## Skill:  
Evaluate conditions in order **a → b → c**. The first true condition determines the hotel as follows:  
- **a = true** → **Songting Hotel** (confirmed by H02, H14, H15).  
- **b = true** → **Hechuan Hotel** (supported by H11, H08, H19; H20's conflict is unresolved).  
- **c = true** → **Hechuan Hotel** (validated by H07, H10).  
- **Default** (all false) → **Hechuan Hotel** (confirmed by H18).  

**Unresolved Alternatives:**  
- **a = true** may occasionally map to other hotels (e.g., H05, H03), but these cases are exceptions or involve conflicting conditions.  
- **b = true** may map to **Yunbo Hotel** (H17) or **Qinglan Hotel** (H20), but no definitive evidence resolves this.  
- **c = true** could map to **Songting Hotel** (H06), but H12 rules out **Qinglan Hotel**.  

**Guidance:**  
- Prioritize **a** first. If **a = true**, select **Songting Hotel** unless overridden by other conditions.  
- If **a = false**, evaluate **b** next. If **b = true**, select **Hechuan Hotel**.  
- If **b = false**, check **c**. If **c = true**, select **Hechuan Hotel**.  
- If all conditions are false, use **Hechuan Hotel** as the default.  
```