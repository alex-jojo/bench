

```markdown
# Work Order Processing Skill for Instance W10

## Application Procedure

1. **Start with Available Outputs**: Begin with the outputs provided in `starting_stock`.
2. **Determine Target**: Identify the target output (e.g., `output:treat_core`, `product-luma`, etc.).
3. **Process Required Steps**:
   - For **local orders**, execute the tool that produces the target output.
   - For **product/delivery orders**, ensure all outputs in the acceptance rule are met.
4. **Inspect**: Use the `inspect` tool to confirm outputs and operations are completed.
5. **Submit**: Use `finish_work_order` or `deliver` when the target is validated.

---

## Conditional Rules

### 1. **Target: `output:treat_core`**
- **Required Step**: Execute `treat_core`.
- **Validation**: Inspect to confirm `output:treat_core` is available.
- **Submission**: Submit via `finish_work_order`.

### 2. **Target: `output:activate_joint`**
- **Required Step**: Execute `activate_joint` (no prerequisites needed).
- **Validation**: Inspect to confirm `output:activate_joint` is available.
- **Submission**: Submit via `finish_work_order`.

### 3. **Target: `output:shape_joint`**
- **Required Step**: Execute `shape_joint` (requires `output:activate_joint`).
- **Validation**: Inspect to confirm `output:shape_joint` is available.
- **Submission**: Submit via `finish_work_order`.

### 4. **Target: `output:calibrate_bench`**
- **Required Step**: Execute `calibrate_bench` (requires `output:treat_core`).
- **Validation**: Inspect to confirm `output:calibrate_bench` is available.
- **Submission**: Submit via `finish_work_order`.

### 5. **Target: `output:tune_unit`**
- **Required Step**: Execute `tune_unit` (requires `output:assemble_unit` and `output:shape_joint`).
- **Validation**: Inspect to confirm `output:tune_unit` is available.
- **Submission**: Submit via `finish_work_order`.

### 6. **Target: `output:package_unit`**
- **Required Step**: Execute `package_unit` (requires `output:tune_unit`).
- **Validation**: Inspect to confirm `output:package_unit` is available.
- **Submission**: Submit via `finish_work_order`.

---

### 7. **Target: `product-luma` (acceptance rule: `form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`)**  
- **Required Steps**:  
  1. Execute `form_core` (requires `output:treat_core` from starting stock).  
  2. Execute `shape_joint` (requires `output:activate_joint`).  
  3. Execute `assemble_unit` (requires `form_core` and `shape_joint`).  
  4. Execute `calibrate_bench` (requires `output:treat_core`).  
  5. Execute `tune_unit` (requires `assemble_unit` and `shape_joint`).  
  6. Execute `package_unit` (requires `tune_unit`).  
- **Validation**: Inspect to confirm all outputs are available.  
- **Submission**: Submit via `finish_work_order`.

---

### 8. **Target: `product-vela` (acceptance rule: `form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`)**  
- **Required Steps**:  
  1. Execute `shape_joint` (requires `output:activate_joint`).  
  2. Execute `assemble_unit` (requires `form_core` and `shape_joint`).  
  3. Execute `calibrate_bench` (requires `output:treat_core`).  
  4. Execute `tune_unit` (requires `assemble_unit` and `shape_joint`).  
  5. Execute `package_unit` (requires `tune_unit`).  
- **Validation**: Inspect to confirm all outputs are available.  
- **Submission**: Submit via `finish_work_order`.

---

## Unresolved Cases

1. **Dependency Conflicts**:  
   - `form_core` may be required even if `treat_core` is in starting stock (e.g., for `product-luma`).  
   - `shape_joint` may require `form_core` or `treat_core` in some workflows, but this is unconfirmed in the evidence.

2. **Prerequisite Ambiguity**:  
   - `calibrate_bench` may depend on `form_core` or `treat_core` in some cases, but this is not explicitly stated.  
   - `tune_unit` may require additional inputs (e.g., `calibrate_bench`) not observed in the trajectory.

3. **Tool Failures**:  
   - If a tool fails due to missing prerequisites (e.g., `form_core` in R11), the work order ends immediately, and the workpiece is scrapped.  
   - The system does not clarify whether unobserved dependencies (e.g., `form_core` for `shape_joint`) are required.

4. **Starting Stock vs. Processing**:  
   - Some outputs in starting stock (e.g., `treat_core`) may need explicit processing (e.g., `treat_core`) to be valid for downstream steps.  
   - The system does not consistently validate starting stock outputs for use in subsequent steps.

---

## Notes

- **Single-Use Processing**: Reusing completed outputs is allowed, but repeating a completed operation or missing a prerequisite permanently scraps the workpiece.  
- **Submission Rules**:  
  - `finish_work_order` is used for local/product orders.  
  - `deliver` is used for delivery orders, but only if all acceptance rule outputs are met.  
- **Error Handling**: Failed tool executions (e.g., `form_core` in R11) terminate the work order and end the order immediately.  
```