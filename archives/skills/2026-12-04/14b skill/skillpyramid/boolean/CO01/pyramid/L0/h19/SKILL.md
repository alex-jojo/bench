---
name: CO-co01-h19
description: |
  **Skill**:
---

**Skill**:  
If the file path starts with `sdk/tests/`, the team is `@example/quality`.  

**Observations**:  
- In **H19**, the path `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts` triggered condition **b** (starts with `sdk/tests/`). The incorrect submission of `@example/payments` confirms that **condition b maps to a team other than payments**.  
- The correct label for **condition b** is likely `@example/quality`, as this aligns with test-related files being handled by the quality team.  

**Unresolved Alternatives**:  
- No other examples are provided to confirm the mapping of **condition b** definitively.  
- The team for **condition b** could theoretically be `@example/sdk-tooling` or `@example/core`, but `@example/quality` is the most plausible based on the context of test files.  

**Instance-Specific Guidance**:  
For paths starting with `sdk/tests/`, assign `@example/quality` unless further rules override this.
