

```markdown
# Work Order Processing Skill (Instance W11)

## Application Procedure

1. **Inspect Available Outputs**: Use the `inspect` tool to confirm current `available_outputs` and `remaining_resources`.
2. **Check Target Requirements**: Verify if the target output is already present in `available_outputs`.
3. **Process Required Tools**:
   - If the target output is missing, execute the appropriate tool based on the target's acceptance rule.
   - Ensure all prerequisites for the target are met (e.g., `form_core` before `assemble_unit`).
4. **Submit When Ready**: Use `finish_work_order` or `deliver` only when all target outputs are in `available_outputs`.

## Conditional Rules

### 1. **Direct Output Availability**
- **If** the target output is already in `available_outputs` (e.g., `output:treat_core` from starting stock):
  - **Do not** reprocess the tool (e.g., `treat_core` again) as it results in a "reprocessing initially spent operation" failure.
  - **Use** `finish_work_order` to end the order.

### 2. **Tool Dependencies**
- **`assemble_unit`** requires:
  - `output:form_core` (from `form_core` tool)
  - `output:treat_core` (from starting stock or prior processing)
- **`package_unit`** requires `output:assemble_unit` (from prior steps).
- **`tune_unit`** requires `output:shape_joint` and `output:assemble_unit` (if not already present).
- **`calibrate_bench`** requires `output:treat_core` and `output:form_core` (if not already present).
- **`shape_joint`** requires `output:activate_joint` (from starting stock or prior processing).

### 3. **Single-Use Processing**
- **Reprocessing** a completed tool (e.g., `treat_core` again) is invalid and scraps the workpiece.
- **Missing prerequisites** (e.g., `form_core` for `assemble_unit`) result in irreversible failure.

### 4. **Target-Specific Rules**
- **`output:treat_core`**: Directly produced by `treat_core` tool. No prior steps required.
- **`output:form_core`**: Requires `output:treated_core` (from starting stock or prior processing).
- **`output:activate_joint`**: Directly produced by `activate_joint` tool. No prior steps required.
- **`output:shape_joint`**: Requires `output:activate_joint` (from starting stock or prior processing).
- **`output:assemble_unit`**: Requires `output:form_core` and `output:treat_core`.
- **`output:calibrate_bench`**: Requires `output:treat_core` and `output:form_core`.
- **`output:tune_unit`**: Requires `output:shape_joint` and `output:assemble_unit`.
- **`output:package_unit`**: Requires `output:assemble_unit` and `output:tune_unit`.

### 5. **Submission Conditions**
- **`finish_work_order`**: Valid only when the target output (e.g., `output:assemble_unit`) is in `available_outputs`.
- **`deliver`**: Valid only when the workpiece meets the product acceptance rule (e.g., all required outputs are present).

## Unresolved Cases

1. **`form_core` Prerequisites**: 
   - The `form_core` tool may require an untested input (e.g., `calibrate_bench` or `tune_unit`) beyond `output:treated_core`.
   - The trajectory in R11 failed due to a missing prerequisite, but the exact input is unresolved.

2. **`shape_joint` and `calibrate_bench` Dependencies**:
   - The sequence of `shape_joint` → `calibrate_bench` is observed, but alternative orders (e.g., `calibrate_bench` first) may be valid under different conditions.
   - The role of `calibrate_bench` in the sequence is not explicitly defined in the rules.

3. **`package_unit` Requirements**:
   - The product-orion acceptance rule may require `package_unit` even if it's not explicitly listed in the starting stock.
   - The trajectory in R19 failed due to missing `package_unit`, but the exact acceptance rule is unverified.

4. **`tune_unit` Prerequisites**:
   - The `tune_unit` tool may require additional inputs (e.g., `assemble_unit` or `calibrate_bench`) not explicitly stated in the tool’s description.
   - The failure in R15 could stem from an unobserved dependency.

5. **`assemble_unit` Redundancy**:
   - The `assemble_unit` tool may be redundant if `form_core` and `treat_core` are sufficient for the target, but this is untested.

## Notes
- **Legal Operations**: Independent legal operations may be reordered, but dependencies (e.g., `form_core` before `assemble_unit`) must be respected.
- **Work Units**: No work units left renders processing attempts ineffective.
- **Inspection**: The `inspect` step confirms available outputs and completed operations but does not infer missing prerequisites.
```