---
name: CO-co01-h11
description: |
  Skill for Future Cases
---

### Skill for Future Cases

**Observation**:  
When a file path includes directories `v2` or `models` (conditions **d** or **e**), but the filename does **not** end with `.py` (condition **f** is false), the file does **not** fall under `@example/sdk-tooling`. This path instead defaults to `@example/core`.

**Supporting Evidence**:  
- **Trajectory H11** shows that `v2` and `models` directories are present, but the `.ts` extension disqualifies it from `@example/sdk-tooling`.  
- The default label (`@example/core`) applies when none of the ordered conditions (e.g., `a`, `b`, or `c AND d AND e AND f`) are met.

**Unresolved Alternatives**:  
- If the three ordered conditions for this instance are not explicitly defined (e.g., if `c OR d OR e` alone triggers `@example/sdk-tooling`), this rule may need reevaluation. However, the feedback from H11 confirms that `.ts` files with `v2/models` are **not** `@example/sdk-tooling`.

**Instance-Specific Guidance**:  
Always check if the filename ends with `.py` (condition **f**) when evaluating paths with `v2` or `models`. If **f** is false, the file likely belongs to `@example/core` unless another condition (e.g., **a** or **b**) is met.
