# Product-Vela Production Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-vela by sequentially executing required processing steps using preexisting activated joint and treated core outputs.

## Possible Strategies
1. Use preexisting `output:activate_joint` and `output:treat_core` as starting points
2. Execute missing steps in this optimal order: 
   - `form_core` (requires `treat_core`)
   - `shape_joint` (requires `activate_joint`)
   - `assemble_unit` (requires `form_core` and `shape_joint`)
   - `calibrate_bench` 
   - `tune_unit` 
   - `package_unit`
3. Submit final product via `finish_work_order`

## Retrieved Lessons
- **Form Core When Treated Core is Preexisting** (dependency-w06-r02): Directly execute `form_core` with existing `treat_core`
- **Sequential Processing for Product Delivery** (dependency-w06-r10): Follow the validated sequence of operations
- **Tuning-Station Output Production** (dependency-w06-r17): Execute `tune_unit` after prerequisite steps

## Execution Checklist
1. **Verify Starting Stock**: Confirm `output:activate_joint` and `output:treat_core` are available
2. **Form Core**: 
   - Action: `form_core`
   - Input: `treat_core` (preexisting)
   - Output: `form_core`
3. **Shape Joint**: 
   - Action: `shape_joint`
   - Input: `activate_joint` (preexisting)
   - Output: `shape_joint`
4. **Assemble Unit**: 
   - Action: `assemble_unit`
   - Input: `form_core` (new) + `shape_joint` (new)
   - Output: `assemble_unit`
5. **Calibrate Bench**: 
   - Action: `calibrate_bench`
   - Input: None (direct execution)
   - Output: `calibrate_bench`
6. **Tune Unit**: 
   - Action: `tune_unit`
   - Input: `assemble_unit` (new)
   - Output: `tune_unit`
7. **Package Unit**: 
   - Action: `package_unit`
   - Input: `tune_unit` (new)
   - Output: `package_unit`
8. **Final Submission**: 
   - Action: `finish_work_order`
   - Input: All intermediate outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`)
   - Output: `product-vela`

## Cautions
- Monitor remaining work_units (24 available) - each processing step consumes 1 unit
- Ensure no steps are skipped - missing prerequisites will cause submission failure
- Verify all outputs are available via `inspect` before final submission
- Do not reuse completed operations - this will scrap the workpiece
- The sequence is optimized for minimal calls (32 available) - avoid unnecessary steps