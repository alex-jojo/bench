---
name: CO-co12-h10
description: |
  The correct team for the path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` is `@example/sdk-tooling`. This suggests that the conditions for team assignment must prioritize the filename ending with `.py` (condition f) over the path starting with `sdk/tests/` (condition b). While the problem's stated conditions prioritize `a`, `b`, and `c/d/e` in order, the example indicates that condition f (filename ends with `.py`) may override these in practice.
---

The correct team for the path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` is `@example/sdk-tooling`. This suggests that the conditions for team assignment must prioritize the filename ending with `.py` (condition f) over the path starting with `sdk/tests/` (condition b). While the problem's stated conditions prioritize `a`, `b`, and `c/d/e` in order, the example indicates that condition f (filename ends with `.py`) may override these in practice. 

**Skill:**  
The team assignment depends on the filename ending with `.py` (condition f) overriding the path starting with `sdk/tests/` (condition b). This implies that the conditions are not strictly ordered as described, and filename-based rules may take precedence in certain cases. The evidence from the example (`test_dispatch_codec.py`) confirms that `.py` files are classified under `@example/sdk-tooling`, even when the path starts with `sdk/tests/`. 

**Instance-specific guidance:**  
- If the filename ends with `.py`, prioritize `@example/sdk-tooling` over `@example/quality`.  
- Conditions `a`, `b`, and `c/d/e` may not fully govern the assignment in all scenarios.  
- Unresolved alternatives: The exact ordering of conditions remains unclear, but `.py` files consistently map to `@example/sdk-tooling` in this case.
