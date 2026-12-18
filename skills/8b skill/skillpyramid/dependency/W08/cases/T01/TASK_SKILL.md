# Product Nova Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-nova by sequentially processing core and joint components, assembling, tuning, and packaging the unit.

## Possible Strategies
1. Use pre-existing `output:treat_core` and `output:activate_joint` from starting_stock
2. Execute required processing in this order: form_core → shape_joint → assemble_unit → tune_unit → package_unit
3. Submit final product using `finish_work_order` after completing all required outputs

## Retrieved Lessons
- **Core Preparation**: `form_core` must be executed first to create the formed core (dependency-w08-r05)
- **Joint Processing**: `shape_joint` requires pre-existing `activate_joint` (dependency-w08-r04)
- **Assembly Dependency**: `assemble_unit` needs `form_core`, `shape_joint`, and `activate_joint` (dependency-w08-r05)
- **Final Submission**: `finish_work_order` requires all outputs in the product-nova acceptance rule (dependency-w08-r18)

## Execution Checklist
1. **Confirm Inputs**: 
   - Check `output:treat_core` (already present)
   - Check `output:activate_joint` (already present)
2. **Form Core**: 
   - Execute `form_core` (consumes 1 work unit)
   - Verify `output:form_core` is available
3. **Shape Joint**: 
   - Execute `shape_joint` (consumes 1 work unit)
   - Verify `output:shape_joint` is available
4. **Assemble Unit**: 
   - Execute `assemble_unit` (consumes 1 work unit)
   - Verify `output:assemble_unit` is available
5. **Tune Unit**: 
   - Execute `tune_unit` (consumes 1 work unit)
   - Verify `output:tune_unit` is available
6. **Package Unit**: 
   - Execute `package_unit` (consumes 1 work unit)
   - Verify `output:package_unit` is available
7. **Submit Product**: 
   - Execute `finish_work_order` (no work unit cost)
   - Confirm all required outputs (`product-nova`) are available

## Cautions
- Do not skip steps: Missing any processing step will scrap the workpiece
- Monitor work units: 5 steps consume 5 units (24 available)
- Verify submission tool: Use `finish_work_order` for product acceptance, not `deliver`
- Check remaining calls: 32 available calls sufficient for this workflow
Current observations and environment feedback always override this skill.