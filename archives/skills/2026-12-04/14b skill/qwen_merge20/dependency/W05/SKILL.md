

```markdown
# Synthesized Skill: Product Assembly and Delivery Workflow

## Application Procedure
1. **Inspect Starting Stock**: Use `inspect` to verify which outputs are already available (e.g., `output:activate_joint`, `output:treat_core`).
2. **Determine Required Outputs**: Identify the target output (e.g., `output:form_core`, `output:deliver`) and map it to the required sequence.
3. **Execute Processing Steps**:
   - **Form Core**: If `output:form_core` is needed and not in starting_stock, run `form_core` (note: uncertain if `treat_core` is a prerequisite; test if missing).
   - **Shape Joint**: Run `shape_joint` only after `activate_joint` is available (requires `activate_joint` first).
   - **Assemble Unit**: Run `assemble_unit` only after `shape_joint` is completed.
   - **Calibrate Bench**: Run `calibrate_bench` only after `assemble_unit` is completed.
   - **Tune Unit**: Run `tune_unit` after `assemble_unit` and `calibrate_bench` (uncertain if additional steps like `package_unit` are required).
   - **Package Unit**: Run `package_unit` after `tune_unit` (failure without it may block delivery).
4. **Verify Outputs**: Use `inspect` after each step to confirm availability of required outputs.
5. **Submit**: Use `deliver` or `finish_work_order` only when all required outputs for the target are available (e.g., `output:package_unit` for delivery).

---

## Conditional Rules

### 1. **Form Core Dependency**
- **If** `output:form_core` is required and not in starting_stock:
  - **Run** `treat_core` (uncertain if prerequisite; test if missing).
  - **Run** `form_core` (confirmed in R02 when `treat_core` was present in starting_stock).
- **Else** (if `output:form_core` is in starting_stock), skip.

### 2. **Shape Joint Prerequisite**
- **Run** `shape_joint` **only after** `activate_joint` is available.
- **Failure** to run `shape_joint` without `activate_joint` results in irreversible failure (R12).

### 3. **Assemble Unit Prerequisite**
- **Run** `assemble_unit` **only after** `shape_joint` is completed (R14).
- **Failure** to run `assemble_unit` without `shape_joint` results in irreversible failure.

### 4. **Calibrate Bench Prerequisite**
- **Run** `calibrate_bench` **only after** `assemble_unit` is completed (R15).
- **Failure** to run `calibrate_bench` without `assemble_unit` results in irreversible failure.

### 5. **Tune Unit Prerequisite**
- **Run** `tune_unit` **after** `assemble_unit` and `calibrate_bench`.
- **Uncertain** if additional steps (e.g., `package_unit`) are required (R17).

### 6. **Package Unit Prerequisite**
- **Run** `package_unit` **after** `tune_unit` and other steps (R18).
- **Failure** to run `package_unit` may block delivery (R20).

### 7. **Delivery Prerequisite**
- **Run** `deliver` **only after** `package_unit` is available.
- **Failure** to deliver without `package_unit` results in rejection (R20).

---

## Unresolved Cases

### 1. **Form Core Dependency**
- **Uncertainty**: Whether `treat_core` is a prerequisite for `form_core`. R02 shows success with `treat_core` in starting_stock, but R11 shows failure without it. This may indicate a dependency, but further testing is needed.

### 2. **Tune Unit Dependencies**
- **Uncertainty**: Whether `tune_unit` requires additional steps beyond `assemble_unit` and `calibrate_bench` (e.g., `package_unit` or `inspect`).

### 3. **Package Unit Requirements**
- **Uncertainty**: Whether `package_unit` requires `tune_unit` alone or a combination of other outputs (R18).

### 4. **Reordering Steps**
- **Allowed**: Independent operations (e.g., `calibrate_bench` before `tune_unit`) may be reordered if prerequisites are met, but this is untested (R09, R10).

### 5. **Product-Vela Acceptance Rules**
- **Uncertainty**: Whether additional outputs (e.g., `tune_unit`, `package_unit`) are required for `product-vela` beyond `form_core`, `treat_core`, and `calibrate_bench` (R19).

---

## Constraints
- **Single-Use Processing**: Repeating a completed operation (e.g., re-running `form_core`) permanently scraps the workpiece.
- **Resource Limits**: Each processing step consumes 1 work unit. No work units left means processing has no effect.
- **Submission Rules**: Use `deliver` for product delivery and `finish_work_order` for local targets. Submission ends the order immediately.
```