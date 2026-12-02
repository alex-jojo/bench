---
name: CO-co01-h06
description: |
  Provisional Skill for File Ownership Assignment
---

### Provisional Skill for File Ownership Assignment

**Observation from H06**:  
If the path starts with `sdk/tests/`, the team is **@example/quality**. This is confirmed by the correct submission in trajectory H06 for the path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts`.

**Rule Structure**:  
1. **Condition 1**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to **@example/payments**.  
2. **Condition 2**: If the path starts with `sdk/tests/` (but not under `payments`), assign to **@example/quality**.  
3. **Condition 3**: If any directory in the path contains `generated`, `v2`, or `models`, assign to **@example/sdk-tooling**.  
4. **Default**: Assign to **@example/core**.  

**Unresolved Alternatives**:  
- No evidence yet confirms how `sdk/src/` paths (outside `payments`) or `generated/v2/models`-containing paths behave.  
- The interaction between `v2` and `sdk/tests/` (e.g., `sdk/tests/v2/...`) is not tested here.  

**Instance-Specific Guidance**:  
Prioritize the order of conditions as stated. For paths under `sdk/tests/`, **@example/quality** is the immediate fallback unless overridden by deeper directory rules (e.g., `v2`).
