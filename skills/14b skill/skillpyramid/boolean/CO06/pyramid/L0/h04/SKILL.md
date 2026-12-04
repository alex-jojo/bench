---
name: CO-co06-h04
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observation**:  
When a file path starts with `sdk/tests/` (Condition **b** is true), the correct team is **@example/quality**, not **@example/core**.  

**Supporting Evidence**:  
- Trajectory **H04** shows that a path starting with `sdk/tests/` was incorrectly labeled as `@example/core`. The feedback explicitly confirms this was wrong, ruling out `@example/core` for such paths.  
- No evidence contradicts the hypothesis that `sdk/tests/` paths map to `@example/quality`.  

**Unresolved Alternatives**:  
- The rule for `sdk/tests/` paths could also map to `@example/sdk-tooling` or `@example/core` in edge cases (e.g., files in `sdk/tests/generated/`), but no such examples exist in the feedback.  
- Condition **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) is not met here, so it does not override Condition **b**.  

**Instance-Specific Guidance**:  
- For paths starting with `sdk/tests/`, assign **@example/quality** unless another condition (e.g., `payments` directory) explicitly overrides it.  
- Avoid defaulting to `@example/core` for test files unless explicitly required by additional rules.  

**Example**:  
`sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` → **@example/quality** (not `@example/core`).
