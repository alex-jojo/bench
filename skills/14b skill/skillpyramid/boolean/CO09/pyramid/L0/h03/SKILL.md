---
name: CO-co09-h03
description: |
  Skill:
---

### Skill: 
**When the path starts with `sdk/tests/` (condition b) but does not match condition a (directory after `sdk/tests/` is `payments`), and the path includes `v2` (condition d), the correct team is not `@example/payments`. Instead, evaluate the presence of `v2` and the file's purpose in testing. If the file is part of a test suite for a module (e.g., `orders`), it may belong to `@example/quality` or `@example/sdk-tooling`, depending on whether the tests are for core functionality or tooling.**

**Evidence:**  
- Trajectory H03 shows that a path starting with `sdk/tests/` (condition b) and containing `v2` (condition d) was incorrectly labeled as `@example/payments`.  
- The correct team for such a file likely depends on whether the test is for a core module (`@example/core`) or testing infrastructure (`@example/quality`/`@example/sdk-tooling`).  

**Unresolved Alternatives:**  
- The presence of `v2` alone may not definitively determine the team without additional context (e.g., whether the file is a generated model or part of a tooling suite).  
- The exact mapping between conditions (e.g., `d` or `e`) and labels remains ambiguous without explicit rules for this instance.  

**Guidance:**  
- If a path starts with `sdk/tests/` and includes `v2`, prioritize `@example/quality` or `@example/sdk-tooling` over `@example/payments` unless the file directly relates to the `payments` module.  
- Further data is needed to distinguish between `@example/quality` and `@example/sdk-tooling` for test files in `sdk/tests/`.
