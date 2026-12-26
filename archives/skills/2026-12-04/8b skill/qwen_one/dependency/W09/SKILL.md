

### Reusable Skill: Sequential Processing with Inspection and Prerequisite Checks

**Supported Rules and Applicability:**
1. **Initial Inspection**: Begin with `inspect` to identify available outputs and starting stock. This ensures alignment with the work order's initial state and detects pre-existing materials (e.g., `output:activate_joint` in R04).
2. **Dependency-Driven Processing**: Execute tools in an order that satisfies prerequisites. For example:
   - If `output:form_core` is required and `output:treat_core` is already present (as in R02), directly apply `form_core`.
   - For multi-step tasks (e.g., R08), follow a sequence like `activate_joint → shape_joint → calibrate_bench → tune_unit → package_unit → deliver`, ensuring each step's inputs are available.
3. **Post-Step Inspection**: After each tool use, inspect again to confirm the output is added to `available_outputs` (e.g., R01 checks `output:treat_core` after `treat_core`).
4. **Submission**: Use `finish_work_order` or `deliver` only when all required outputs are present. Avoid premature submission (e.g., R18 failed due to incomplete processing).
5. **Error Handling**: If a step fails due to missing prerequisites (e.g., R11's `form_core` failure), resolve dependencies first (e.g., `shape_joint` must precede `form_core` if required).

**Unresolved Cases:**
- **Ambiguous Prerequisites**: Some workflows (e.g., R15) failed due to missing intermediate steps. The skill assumes dependencies are explicitly defined by the work order's acceptance rules, but no explicit rule exists to infer missing steps (e.g., `calibrate_bench` before `tune_unit`).
- **Optimal Call Efficiency**: While most trajectories use 2–7 calls, some (e.g., R07) use 5 calls for 4 outputs. The skill prioritizes correctness over minimal calls but may not always align with optimal efficiency.

**Example Workflow:**
1. `inspect` → Confirm starting stock (e.g., `output:treat_core` in R05).
2. Apply required tools in dependency order (e.g., `form_core` → `assemble_unit` → `package_unit`).
3. Re-inspect after each step to validate outputs.
4. Submit via `finish_work_order` or `deliver` once all outputs are achieved.

This skill balances correctness, prerequisite checks, and adaptability to starting stock, while preserving unresolved cases where dependencies are not explicitly defined.