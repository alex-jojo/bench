

**Skill:**  
The team is determined by evaluating the conditions in the following order:  
1. **Condition a**: If the directory immediately after `sdk/src/` is `payments`, the team is `@example/payments`.  
2. **Condition d**: If any directory component is `v2`, the team is `@example/quality`.  
3. **Condition e**: If any directory component is `models`, the team is `@example/core`.  
4. **Default**: If none of the above conditions are met, the team defaults to `@example/core`.  

**Instance-Specific Guidance:**  
- **Condition a** takes precedence over **d** and **e** when both are true.  
- **Condition d** overrides **a** if both are true, as seen in conflicting feedback (e.g., H02).  
- **Condition e** overrides **d** if both are true, as in H11.  
- **Condition b** (path starts with `sdk/tests/`) and **condition c** (directory contains `generated`) are not explicitly prioritized in the rules but may conflict with other conditions.  

**Unresolved Alternatives:**  
- The evaluation order of **d** and **e** is unclear in some cases (e.g., H11).  
- The default team (`@example/core`) is used when none of the conditions are met, but this is not explicitly defined in the rules.  
- **Condition b** (path starts with `sdk/tests/`) and **condition c** (directory contains `generated`) may override other conditions in specific contexts, but their priority is not fully clarified.  

**Example Application:**  
For the file path `sdk/src/payments/v2/generated/codecs/refund_codec.ts`:  
- **Condition a** is true (directory after `sdk/src/` is `payments`).  
- **Condition d** is true (directory contains `v2`).  
- **Condition e** is true (directory contains `generated`).  
- **Feedback** indicates that **d** takes precedence over **a**, resulting in the team `@example/quality`.  

**Final Decision:**  
Always evaluate **a** first, then **d**, then **e**, and default to `@example/core` if none apply. Conflicts between conditions are resolved based on feedback, with **d** and **e** overriding **a** in specific cases.