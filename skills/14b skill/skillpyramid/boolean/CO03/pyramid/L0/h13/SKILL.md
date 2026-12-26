---
name: CO-co03-h13
description: |
  **Provisional Skill for This Instance**
---

**Provisional Skill for This Instance**  
When a file path starts with `sdk/tests/payments/` (satisfying condition **a**), the correct team is **@example/payments**, not **@example/quality**. This is confirmed by the feedback for trajectory **H13**, where the incorrect submission of `@example/quality` was ruled out.  

**Key Observations**  
- The path `sdk/tests/payments/v1/custom/models/test_refund.py` triggers condition **a** (immediate `payments` directory after `sdk/tests/`).  
- Condition **a** takes precedence over other conditions (e.g., **b**, **c**, **d**, **e**, **f**), so the filename (`test_refund.py`) and deeper directories (e.g., `models`) are irrelevant for this case.  
- **@example/quality** is incorrect here, but alternative mappings (e.g., **@example/sdk-tooling** or **@example/core**) remain untested and unresolved.  

**Future Guidance**  
For paths starting with `sdk/src/payments/` or `sdk/tests/payments/`, assign **@example/payments** unless overridden by a higher-priority condition (not applicable here). Avoid assuming `@example/quality` for test files unless explicitly indicated by other rules.
