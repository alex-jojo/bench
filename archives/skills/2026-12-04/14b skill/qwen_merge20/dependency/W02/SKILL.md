

# Synthesized Skill: Product Assembly and Output Generation Workflow

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to confirm available outputs from `starting_stock` and determine missing prerequisites for the target.
2. **Execute Required Processing**:
   - **Core Processing**: If `output:form_core` is required, execute `form_core` first. If `treat_core` is already present, verify whether `form_core` is a prerequisite (context-dependent).
   - **Joint Processing**: Execute `activate_joint` before `shape_joint` (if `shape_joint` is required). Ensure `output:activate_joint` is available before `shape_joint`.
   - **Fixture Calibration**: Run `calibrate_bench` if required for assembly or delivery, ensuring it precedes `assemble_unit`.
   - **Assembly and Tuning**: Complete `assemble_unit` before `tune_unit` and `package_unit`. These steps are prerequisites for delivery.
   - **Packaging**: Execute `package_unit` after `assemble_unit` and `tune_unit` for delivery acceptance.
3. **Submission**:
   - Use `finish_work_order` for local orders requiring named outputs.
   - Use `deliver` for product delivery orders, ensuring all outputs in the acceptance rule are present (e.g., `output:package_unit`).

## Conditional Rules
### Prerequisites
- **`form_core`** must be executed if not present in `starting_stock` or if the target explicitly requires it (e.g., `product-nova`).
- **`treat_core`** is not a prerequisite for `form_core` in all cases, but may be required for some workflows (e.g., if `form_core` fails without it).
- **`shape_joint`** requires `output:activate_joint` to be available.
- **`assemble_unit`** requires all prior outputs (e.g., `form_core`, `shape_joint`, `calibrate_bench`), and may fail if `tune_unit` is missing in some contexts.
- **`package_unit`** is mandatory for delivery acceptance, even if other steps are completed.

### Output Requirements
- **Product-Nova**: Requires `output:form_core`, `output:activate_joint`, `output:shape_joint`, `output:calibrate_bench`, `output:assemble_unit`, `output:tune_unit`, and `output:package_unit`.
- **Product-Luma**: Requires `output:form_core`, `output:activate_joint`, `output:shape_joint`, `output:calibrate_bench`, and `output:assemble_unit` (may require additional steps if delivery is the target).
- **Delivery Orders**: Must include all outputs specified in the product's acceptance rule, including `output:package_unit`.

### Reordering and Independence
- Independent operations (e.g., `inspect`, `finish_work_order`) can be reordered, but critical sequences (e.g., `form_core` → `treat_core` → `assemble_unit`) must follow dependency rules.
- Repeating a completed operation (e.g., `form_core` after it's already available) will scrap the workpiece.

## Unresolved Cases
1. **Universal Dependencies**: Whether `form_core` is universally required before `treat_core` or if `treat_core` can suffice in some contexts (e.g., if `form_core` is pre-existing).
2. **Order Flexibility**: Whether `calibrate_bench` can be deferred after `assemble_unit` in some workflows (e.g., if it is independent of assembly).
3. **Alternative Paths**: Whether `tune_unit` or `package_unit` can be omitted in non-delivery targets, or if they are always required for product acceptance.
4. **Prerequisite Ambiguity**: The exact inputs required for `assemble_unit` and `tune_unit` (e.g., whether `tune_unit` depends on `package_unit` or `inspect`).

## Notes
- **Failed Submission Evidence**: A failed `finish_work_order` or `deliver` indicates missing outputs in the acceptance rule (e.g., `package_unit` for delivery).
- **Resource Constraints**: Processing steps consume work units, and repeated failed attempts may deplete resources, leading to inaction. Use `inspect` to confirm availability before executing steps.
- **Generalization Limitations**: This skill applies to the observed workflows but may require adjustments for tasks with different starting stocks or acceptance rules.