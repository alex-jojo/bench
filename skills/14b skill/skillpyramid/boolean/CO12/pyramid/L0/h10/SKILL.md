---
name: CO-co12-h10
description: |
  **Skill for this instance:**
---

**Skill for this instance:**  
If the file path starts with `sdk/tests/`, the owning team is **@example/sdk-tooling**.  

**Observations from trajectory H10:**  
- Path: `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py`  
- Matches condition **b** (starts with `sdk/tests/`).  
- Correct label: `@example/sdk-tooling` confirms this mapping.  

**Unresolved alternatives:**  
- No evidence yet for how other conditions (e.g., `generated`, `v2`, `models`) map to teams.  
- The default team (if none of the conditions apply) remains unspecified.  

**Future guidance:**  
- Prioritize condition **b** (paths starting with `sdk/tests/`) for `@example/sdk-tooling`.  
- Test other conditions (e.g., `generated`, `v2`, `models`) in separate examples to complete the mapping.
