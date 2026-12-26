---
name: CO-co11-h11
description: |
  Skill: Path-based Team Assignment for SDK Files using priority-based hierarchy
---

### Skill: Path-based Team Assignment for SDK Files using priority-based hierarchy

**Observation**:  
In this case, the file path is `sdk/tests/orders/v1/generated/models/dispatch.test.ts`. The path starts with `sdk/tests/` (Condition **b** is true) and contains the directory `generated` (Condition **c** is true) and `models` (Condition **e** is true). The filename does not end in `.py` (Condition **f** is false).

**Rule Derived**:  
[reuse skill: priority-based-path-to-team-mapping | when: evaluating file path for team assignment | provides: priority-based team mapping]

**Unresolved Alternative**:  
While the current rule favors **@example/sdk-tooling** for test files with generated/model content, it’s unclear whether **@example/quality** would still apply to test files without such markers (e.g., `sdk/tests/orders/v1/order.test.ts`). This requires further validation.  

**Supporting Trajectory**:  
- **H11** confirms that `sdk/tests/.../generated/models/...` maps to **@example/sdk-tooling**, not **@example/quality**.  

**Action for Future Cases**:  
Delegate to [reuse skill: priority-based-path-to-team-mapping | when: evaluating file path for team assignment | provides: priority-based team mapping] to determine team assignment based on strict priority hierarchy.

## Workflow
[reuse skill: priority-based-path-to-team-mapping | when: evaluating file path for team assignment | provides: priority-based team mapping]

## Verification
Confirm that the [reuse skill: priority-based-path-to-team-mapping | when: evaluating file path for team assignment | provides: priority-based team mapping] correctly assigns:
- Paths meeting condition a to `@example/payments`
- Paths starting with `sdk/tests/` and containing `generated`/`v2`/`models` with `.py` files to `@example/sdk-tooling`
- Paths with `generated`/`v2`/`models` but no `sdk/tests/` prefix to `@example/core`
- All other paths to `@example/quality` by default

## Constraints / Guardrails
- Higher-priority conditions (a > b > c/d/e > f) must override lower ones.
- Do not assume `.py` files in `sdk/src/` paths map to `@example/sdk-tooling` unless condition b is met.
- Avoid using `@example/core` as a default for paths outside `sdk/` or without `generated`/`v2`/`models`.
