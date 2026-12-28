# Product Delivery Sequence with Core-Joint Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product by sequentially validating core formation and joint shaping prerequisites, then assembling and packaging the product for delivery.

## Possible Strategies
1. **Core Formation**: Execute `form_core` to generate the required `output:form_core` using the pre-supplied `treat_core`.
2. **Joint Activation**: Run `activate_joint` to produce the activated joint output.
3. **Joint Shaping**: Use `shape_joint` to shape the joint, relying on the activated joint from step 2.
4. **Assembly**: Assemble the unit using `assemble_unit`, which requires the shaped joint and activated joint.
5. **Packaging**: Package the assembled unit via `package_unit`.
6. **Delivery**: Submit the final product using `deliver` once all outputs are validated.

## Retrieved Lessons
- **Sequential Processing**: Follow the order of `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `package_unit` to ensure dependencies are met.
- **Prerequisite Validation**: Verify each step’s inputs via `inspect` before proceeding.
- **Starting Stock**: Use the pre-supplied `treat_core` as the starting point for `form_core`.

## Execution Checklist
1. **Form Core**:
   - Run `form_core` (requires `treat_core` from starting stock).
   - Confirm `form_core` output is available via `inspect`.

2. **Activate Joint**:
   - Run `activate_joint` (requires `form_core` output from step 1).
   - Confirm `activate_joint` output is available via `inspect`.

3. **Shape Joint**:
   - Run `shape_joint` (requires `activate_joint` output from step 2).
   - Confirm `shape_joint` output is available via `inspect`.

4. **Assemble Unit**:
   - Run `assemble_unit` (requires `shape_joint` and `activate_joint` outputs from steps 3 and 2).
   - Confirm `assemble_unit` output is available via `inspect`.

5. **Package Unit**:
   - Run `package_unit` (requires `assemble_unit` output from step 4).
   - Confirm `package_unit` output is available via `inspect`.

6. **Deliver Product**:
   - Use `deliver` to submit the final product once all outputs are validated.

## Cautions
- **Work Unit Constraints**: Each processing step consumes 1 work unit. Ensure steps are executed in order to avoid exceeding the 24-unit limit.
- **Prerequisite Order**: Missing or incorrect order (e.g., `shape_joint` before `activate_joint`) will fail the work order.
- **Inspect Validation**: Always use `inspect` to confirm outputs are available before proceeding to the next step.
- **Terminal Failure**: Skipping steps or missing prerequisites permanently scraps the workpiece. Repeating completed operations is also invalid.

Current observations and environment feedback always override this skill.