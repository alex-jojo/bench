---
name: CO-co05-h15
description: |
  The observations indicate that when a file path starts with `sdk/tests/` (condition b), it is labeled `@example/core` despite other conditions (like presence of `v2` or `models` directories) being true. This suggests that the evaluation order and condition-to-label mapping prioritize condition b over c/d/e.
---

The observations indicate that when a file path starts with `sdk/tests/` (condition b), it is labeled `@example/core` despite other conditions (like presence of `v2` or `models` directories) being true. This suggests that the evaluation order and condition-to-label mapping prioritize condition b over c/d/e. 

**Skill:**  
If a file path starts with `sdk/tests/`, it is owned by `@example/core`. However, this conclusion is based on a single example and does not account for other potential conditions. The presence of `v2` or `models` directories (condition c/d/e) may not override condition b in this context, but this requires further validation. 

**Unresolved Alternative:**  
The mapping between conditions and labels might vary depending on additional unobserved rules, such as the depth of directories or file types (e.g., `.ts` vs `.py`). The example does not clarify how these factors interact.
