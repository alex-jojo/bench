# Produce Assembly-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the assembly-station output (`output:assemble_unit`) by executing required preprocessing steps and the assembly tool, ensuring all prerequisites are met.

## Possible Strategies
1. **Process Required Inputs**: Execute `treat_core`, `form_core`, `shape_joint`, and `calibrate_bench` to generate necessary intermediate outputs.
2. **Execute Assembly Tool**: Run `assemble_unit` after all required inputs are available.
3. **Submit Result**: Use `finish_work_order` to confirm completion.

## Retrieved Lessons
- **dependency-w05-r14**: `assemble_unit` requires `treat_core`, `form_core`, `calibrate_bench`, and `activate_joint`. These must be explicitly processed.
- **dependency-w05-r05**: Sequential processing of `treat_core` → `form_core` → `shape_joint` → `assemble_unit` ensures compatibility.
- **dependency-w05-r09**: All required outputs (`form_core`, `shape_joint`, `assemble_unit`, etc.) must be present for delivery.

## Execution Checklist
1. **Check Starting Stock**: Confirm no prior operations are listed (as per `starting_stock`).
2. **Process `treat_core`**:
   - Execute `treat_core` to generate `output:treat_core`.
3. **Process `form_core`**:
   - Execute `form_core` to generate `output:form_core`.
4. **Process `shape_joint`**:
   - Execute `shape_joint` to generate `output:shape_joint`.
5. **Process `calibrate_bench`**:
   - Execute `calibrate_bench` to generate `output:calibrate_bench`.
6. **Execute `assemble_unit`**:
   - Run `assemble_unit` to produce `output:assemble_unit`.
7. **Submit Result**:
   - Use `finish_work_order` to confirm the product meets acceptance criteria.

## Cautions
- **Input Availability**: Ensure all required inputs (`treat_core`, `form_core`, `calibrate_bench`, `activate_joint`) are processed before `assemble_unit`.
- **Sequence Dependency**: The order of `treat_core` → `form_core` → `shape_joint` is critical for compatibility with `assemble_unit`.
- **Resource Constraints**: Monitor work units and remaining calls to avoid exceeding limits.
- **Submission**: Use `finish_work_order` only when all acceptance rules are satisfied.