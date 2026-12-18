

```markdown
## Merged Skill for Hotel Selection

**Priority Order**: Evaluate conditions in the sequence **a → b → c**. If all are false, use the default (Qinglan Hotel, based on H12, H14, and H02).

### Condition Mapping
1. **Condition a (meeting before 09:00)**:  
   - **If true**: Select **Qinglan Hotel** (confirmed by H05, H19; H01, H07, H08 rule out Hechuan).  
   - **If false**: Proceed to **condition b**.

2. **Condition b (train arrival)**:  
   - **If true**: Select **Yunbo Hotel** (confirmed by H03, H11, H16; H13, H18 suggest Qinglan, but these are exceptions where other conditions override).  
   - **If false**: Proceed to **condition c**.

3. **Condition c (three consecutive nights)**:  
   - **If true**: Select **Hechuan Hotel** (confirmed by H20).  
   - **If false**: Proceed to default.

### Default Rule  
- **If a, b, c are all false**: Select **Qinglan Hotel** (H12, H14, H02). This aligns with scenarios where group size (f) or first visit (e) influence the default, but no explicit mapping exists for these factors.

### Unresolved Conflicts  
- **Condition a**: Conflicting mappings (Qinglan vs. Songting). H05 and H19 prioritize Qinglan, while H06 and H10 suggest Songting. Further data is needed to resolve this.  
- **Condition b**: Conflicting mappings (Yunbo vs. Qinglan). H03, H11, H16 support Yunbo, while H13, H18 suggest Qinglan. Priority is given to Yunbo due to more consistent feedback.  
- **Condition d/e/f**: No explicit mappings in the three primary conditions. Default assumes Qinglan unless overridden by other factors.

### Instance-Specific Guidance  
- **Always prioritize a > b > c**.  
- **Avoid Hechuan Hotel** when **a** is true (H01, H07, H08).  
- **Use Qinglan Hotel** as the default unless **c** is true (Hechuan) or **f** is true (Qinglan, H12).  
- **Yunbo Hotel** is the safest choice for **b**-true cases, but verify against **a** or **c** if they are also true.
```