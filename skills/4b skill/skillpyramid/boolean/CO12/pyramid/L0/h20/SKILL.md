---
name: CO-co12-h20
description: |
  The file path `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` satisfies **condition b** (path starts with `sdk/tests/`), which maps to the team `@example/quality`. However, the user submitted `@example/sdk-tooling`, which is incorrect.
---

The file path `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` satisfies **condition b** (path starts with `sdk/tests/`), which maps to the team `@example/quality`. However, the user submitted `@example/sdk-tooling`, which is incorrect. 

**Key reasoning**:
- **Condition b** is true (path starts with `sdk/tests/`), so the team is `@example/quality`.
- **Condition c** (directory `generated`) is also true, but **condition b takes precedence** since it is checked first.
- The filename ends with `.py` (condition f), but this is irrelevant here as condition b already determines the team.

**Skill**:  
If a file path starts with `sdk/tests/`, the team is `@example/quality`. However, if a directory component is `generated`, the team is `@example/sdk-tooling`. These conditions are evaluated in order, with `sdk/tests/` taking precedence over `generated`.  

**Unresolved alternative**:  
If the path includes both `sdk/tests/` and `generated`, the team is determined by the first matching condition. This case confirms that `sdk/tests/` overrides `generated`.
