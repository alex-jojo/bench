---
name: CO-co12-h03
description: |
  Skill:
---

### Skill:  
If a file path contains the directory component `generated` (fact **c**), assign it to **@example/sdk-tooling**. This overrides the default `@example/core` label.  

**Evidence**:  
- Trajectory H03: Path includes `generated`, but was incorrectly labeled `@example/core`.  
- Generated code typically falls under SDK tooling responsibilities (e.g., code generation, templates).  

**Unresolved Alternatives**:  
- No evidence yet links `generated` to `@example/quality` or `@example/payments`.  
- Further examples would clarify if `generated` in `sdk/tests/` (fact **b**) or `v2/models` (facts **d** and **e**) changes the team assignment.  

**Guidance**:  
Prioritize fact **c** (presence of `generated`) over the default `@example/core`. Use `@example/sdk-tooling` unless another condition explicitly overrides it.
