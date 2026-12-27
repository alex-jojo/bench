

```markdown
# Skill: Work Order Execution for Target Output

## Application Procedure
1. **Inspect** available_outputs and starting_stock to identify required prerequisites.
2. **Execute tools** in sequence based on the target output's acceptance rules and dependencies.
3. **Reuse available outputs** from starting_stock or previous steps to minimize processing.
4. **Submit** via `finish_work_order` only when all required outputs are present and acceptance criteria are met.
5. **Handle failures** by identifying missing prerequisites and retrying with resolved dependencies.

---

## Conditional Rules

### 1. **Target Output Determination**
- If the target is `output:treat_core`:
  - **Must execute** `treat_core` directly.
  - **No other tools** are required (e.g., `form_core`, `assemble_unit`).
- If the target is `product-orion` or `output:calibrate_bench`:
  - **Must execute** all outputs in the acceptance rule (e.g., `form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`).
  - **Pre-existing starting_stock** (e.g., `treat_core`, `activate_joint`) may be reused but not processed.

### 2. **Prerequisite Dependencies**
- **`form_core` requires**:
  - `treat_core` (starting_stock) or `treat_core` output from prior steps.
  - **Failure** if `treat_core` is missing.
- **`assemble_unit` requires**:
  - `form_core` output (explicit prerequisite).
  - **Failure** if `form_core` is missing.
- **`calibrate_bench` requires**:
  - `treat_core` and `form_core` outputs (explicit prerequisites).
  - **Failure** if either is missing.
- **`tune_unit` requires**:
  - `calibrate_bench` output (explicit prerequisite).
  - **Failure** if `calibrate_bench` is missing.
- **`package_unit` requires**:
  - `assemble_unit` output (explicit prerequisite).
  - **Failure** if `assemble_unit` is missing.
- **`finish_work_order` requires**:
  - All outputs in the acceptance rule for the target (e.g., `form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`).

### 3. **Tool Execution Order**
- **Minimal Path**:
  - `treat_core` → `form_core` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `finish_work_order`.
- **Alternative Paths**:
  - If `treat_core` is pre-supplied, skip processing it.
  - If `activate_joint` is pre-supplied, it may be used directly (e.g., for `shape_joint` or `calibrate_bench`).

### 4. **Handling Failures**
- **If a tool fails** (e.g., `form_core` due to missing `treat_core`):
  - **Do not retry** the same tool; it permanently scrapes the workpiece.
  - **Identify missing prerequisites** and retry with resolved dependencies.
- **If `finish_work_order` fails** (e.g., due to missing `package_unit`):
  - **Re-execute** missing tools (e.g., `package_unit`) to meet acceptance criteria.

### 5. **Reusability of Starting Stock**
- **Pre-supplied outputs** (e.g., `treat_core`, `activate_joint`, `form_core`) may be reused without processing.
- **Do not process** outputs already in starting_stock unless explicitly required by the acceptance rule.

---

## Unresolved Cases
1. **`shape_joint` Dependency**:
   - Whether `shape_joint` requires `assemble_unit` or `treat_core` is untested. The trajectory in R03 skips `shape_joint` when `activate_joint` is pre-supplied, but this may not apply universally.

2. **`calibrate_bench` Ordering**:
   - Whether `calibrate_bench` must precede `tune_unit` or vice versa is unresolved. The trajectory in R06 shows `calibrate_bench` after `shape_joint`, but this may not be mandatory.

3. **`package_unit` Necessity**:
   - Whether `package_unit` is strictly required for `product-orion` acceptance is untested. The rejection in R18 suggests it is critical, but this may depend on the specific instance.

4. **`tune_unit` Prerequisites**:
   - Whether `tune_unit` requires `calibrate_bench` or `assemble_unit` is untested. The failure in R15 indicates a missing prerequisite, but the exact cause is unresolved.

---

## Notes
- **Single-use processing**: Repeating a completed operation or missing a prerequisite permanently scraps the workpiece.
- **Work units**: Inspections and submissions cost zero work units, but tool executions consume one work unit per call.
- **Independent operations**: Legal operations may be reordered as long as dependencies are met.
```