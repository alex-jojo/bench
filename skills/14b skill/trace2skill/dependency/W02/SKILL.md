# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Reference Materials
- [Acceptance Rules](references/acceptance-rules.md): Required output mappings for product targets
- [Dependency Mapping](references/dependency-mapping.md): Guidelines for mapping required outputs to their prerequisites


## Verification and Inspection Protocols
1. **Inspect after each processing step** to confirm available outputs match tool requirements.
2. **Validate prerequisites explicitly** for tools like `form_core`, `treat_core`, and `assemble_unit` using the `inspect` tool.
3. **Balance efficiency with verification** - execute minimal steps but confirm outputs before proceeding.

## Workflow Rules
1. **Verify Prerequisites**: Always use `inspect` before processing to confirm required inputs are available.
2. **Reuse Starting Stock**: Explicitly check `starting_stock` for pre-existing outputs like `output:treat_core` before redundant processing.
3. **Target-Driven Planning**: Map the final target (e.g., `output:shape_joint`) to its dependencies and execute only necessary steps in optimal order.

## Best Practices
- [ ] Inspect available outputs before any processing step
- [ ] Confirm all inputs for the next operation are met
- [ ] Use `starting_stock` outputs to avoid redundant work
- [ ] Plan processing sequence backward from the target output
- [ ] Inspect before final steps (assembly, tuning, delivery) to confirm all prerequisites are met

## Workflow Optimization Strategies
### 1. Targeted Execution & Prioritization
- **Direct Output Mapping**: When the target is a single named output (e.g., `output:calibrate_bench`), execute the corresponding tool immediately (e.g., `calibrate_bench`).
- **Gap Analysis**: Identify missing outputs from `starting_stock` and prioritize operations that fill these gaps (e.g., `shape_joint`, `form_core`).

### 2. Sequential Dependency Fulfillment
- Process operations in a logical order that satisfies prerequisites for subsequent steps. Example workflows:
  - Core preparation: `form_core` → `treat_core`
  - Assembly chain: `shape_joint` → `activate_joint` → `assemble_unit` → `tune_unit`
  - Packaging: `package_unit` requires completion of all prior assembly steps.
- Verify dependencies via `inspect` after irreversible operations (e.g., `form_core`, `assemble_unit`).

### 3. Inspection & Verification
- **Validation Checkpoint**: Use `inspect` after critical steps to confirm outputs are available and operations are recorded (e.g., after calibration or assembly).
- **Proactive Verification**: Implicitly track `available_outputs` after each operation to ensure prerequisites are met without explicit `inspect` calls.
- **Pre-Submission Check**: For delivery orders, validate all acceptance rule outputs (e.g., `shaped joint`, `calibrated fixture`) are completed and valid.

### 4. Submission Guidelines
- Submit via `finish_work_order` or `deliver` immediately when the target output is confirmed, avoiding unnecessary intermediate steps.
- Use `finish_work_order` only when all required outputs are completed and the workpiece meets target acceptance rules.

### 5. Resource Efficiency
- Execute required operations in a single continuous sequence without repetition or backtracking.
- Minimize work unit consumption by avoiding redundant operations and prioritizing critical steps first (e.g., core treatment before assembly).


## File references/acceptance-rules.md

---
name: acceptance-rules
description: Required output mappings for product targets
---

# Product Acceptance Rules

## product-nova
- Required outputs: 
  - output:form_core
  - output:treat_core
  - output:shape_joint
  - output:activate_joint
  - output:assemble_unit
  - output:tune_unit
  - output:package_unit

## product-standard
- Required outputs: 
  - output:form_core
  - output:treat_core
  - output:assemble_unit
  - output:package_unit


## File references/dependency-mapping.md

---
name: dependency-mapping
description: Guidelines for mapping required outputs to their prerequisites
---

# Dependency Mapping Patterns

## Critical Output Dependencies
- **`package_unit`** requires: `assemble_unit`, `tune_unit`, and `calibrate_bench`
- **`tune_unit`** requires: `form_core` and `shape_joint`
- **`treat_core`** requires: `form_core` output as input

## Validation Checklist
1. Before executing a tool, use `inspect` to confirm all required inputs are present
2. Maintain a visual or mental map of output dependencies (e.g., `package_unit` → `tune_unit` → `assemble_unit`)
3. For multi-step processes, complete all intermediate steps before final packaging/submission

