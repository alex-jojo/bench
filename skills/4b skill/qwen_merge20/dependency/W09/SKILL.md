

```markdown
# Skill: W09 Work Order Processing

## Application Procedure

To complete the work order for **product-luma** or **product-vela**, follow these steps:

1. **Inspect** the workpiece to confirm starting_stock availability and initial state.
2. **Process** required tools in sequence based on dependencies and acceptance rules.
3. **Submit** via `finish_work_order` or `deliver` once all target outputs are available.
4. **Handle** exceptions or unresolved dependencies as described.

---

## Conditional Rules

### 1. **Core Processing**
- **If** `output:treat_core` is in starting_stock:
  - Execute `form_core` to produce `output:form_core`.
  - **No additional steps** are required for `form_core` if `treat_core` is pre-supplied.
- **If** `output:form_core` is available:
  - Execute `assemble_unit` to produce `output:assemble_unit`.

### 2. **Joint Processing**
- **If** `output:activate_joint` is in starting_stock:
  - Execute `shape_joint` to produce `output:shape_joint`.
  - **No additional steps** are required for `shape_joint` if `activated_joint` is pre-supplied.
- **If** `output:shape_joint` is available:
  - Execute `calibrate_bench` to produce `output:calibrate_bench`.

### 3. **Final Assembly and Delivery**
- **If** `output:form_core` and `output:assemble_unit` are available:
  - Execute `tune_unit` to produce `output:tune_unit`.
- **If** `output:tune_unit` is available:
  - Execute `package_unit` to produce `output:package_unit`.

### 4. **Submission**
- **If** the target output(s) for the work order are in `available_outputs`:
  - Submit via `finish_work_order` (for local/product orders) or `deliver` (for delivery orders).
- **If** any prerequisite is missing:
  - The workpiece is scrapped, and the order ends.

---

## Supported Cases

- **Product-luma** requires `form_core` and `assemble_unit` for acceptance.
- **Product-vela** requires `treat_core`, `form_core`, `assemble_unit`, and `shape_joint` for acceptance.
- **Delivery orders** require all outputs in the acceptance rule, including `package_unit`.
- **Local orders** require the named output (e.g., `output:form_core`).

---

## Unresolved Cases

1. **`calibrate_bench` Dependency**:
   - Whether `calibrate_bench` is required for `shape_joint` or `tune_unit` is untested. The trajectory includes it, but its necessity is not definitively proven.

2. **`tune_unit` Prerequisites**:
   - The exact inputs for `tune_unit` are unspecified. The failure to process it may stem from missing `assemble_unit` or `package_unit`, but this is unconfirmed.

3. **`package_unit` Requirement**:
   - Whether `package_unit` is mandatory for delivery orders is untested. The trajectory shows it is required in some cases, but this is not universally confirmed.

4. **`shape_joint` Failure**:
   - The failure to process `shape_joint` may be due to an unobserved dependency (e.g., `calibrate_bench`), but the trajectory does not confirm this.

5. **`form_core` Prerequisites**:
   - The failure to process `form_core` in some cases may be due to a missing `calibrate_bench` input, though this is not explicitly stated in the tool’s description.

---

## Notes

- **Single-Use Processing**: Each tool is single-use. Repeating a completed operation or missing a prerequisite permanently scraps the workpiece.
- **Inspection**: Use `inspect` to confirm available outputs and completed operations. It does not infer missing prerequisites.
- **Work Units**: Use only the specified tools and ensure sufficient work units for processing steps.
- **Submission**: Use `finish_work_order` for local/product orders, `deliver` for delivery orders. Submission ends the work order.

This skill synthesizes the most supported paths from the sources, while noting unresolved dependencies and untested possibilities. Always prioritize the fixed acceptance rules and avoid unnecessary steps.