# Product Delivery Core-Joint Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing with partial preprocessing to deliver a qualified product requiring core/joint processing

## Possible Strategies
Sequence core/joint processing steps using available starting_stock, verify required_output completeness through inspection, and finalize with delivery when all prerequisites are met

## Retrieved Lessons
- **dependency-w10-r06** confirms `shape_joint` must precede `assemble_unit` and `calibrate_bench` is required before submission
- **manufacturing-workflow-sequential-processing** validates the need for sequential execution of interdependent operations
- **dependency-w10-r19** highlights that `calibrate_bench` is critical for acceptance, as prior submissions failed without it

## Execution Checklist
1. **Inspect** to confirm availability of `output:shape_joint`, `output:assemble_unit`, and `output:calibrate_bench`
   - If `output:shape_joint` is missing, execute `shape_joint` on `output:activate_joint` (already present in starting_stock)
2. **Execute `assemble_unit`** to produce `output:assemble_unit` (required for product qualification)
3. **Run `calibrate_bench`** to produce `output:calibrate_bench` (mandatory for delivery acceptance)
4. **Inspect** again to verify all required outputs are present: `output:assemble_unit`, `output:calibrate_bench`, `output:treat_core`, `output:form_core`, and `output:activate_joint`
5. **Submit via `deliver`** only when all acceptance criteria are satisfied (as per the delivery tool's requirement)

## Cautions
- Avoid repeating completed operations (e.g., `form_core`, `treat_core`, `activate_joint`) to prevent scrapping the workpiece
- Verify `output:calibrate_bench` is present before submission; prior attempts failed without it
- Ensure sufficient work units remain for all required steps (current allocation: 24 units, 32 remaining calls)
- Do not skip `calibrate_bench` even if operations can be reordered, as it is explicitly required for acceptance

Current observations and environment feedback always override this skill.