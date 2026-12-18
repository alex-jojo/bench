# Product Delivery Sequence with Sequential Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a sequential workflow to produce and deliver a qualified product starting from a treated core, ensuring all required processing steps are completed in the correct order.

## Possible Strategies
1. Use the treated core from starting stock as the foundation
2. Follow the dependency chain: form_core → shape_joint → assemble_unit → tune_unit → calibrate_bench → package_unit → deliver
3. Verify prerequisites at each step using `inspect`
4. Prioritize steps that consume work units efficiently

## Retrieved Lessons
- **Core Formation**: Must execute `form_core` after confirming `treat_core` is available (dependency-w09-r11)
- **Joint Shaping**: Requires inspection to confirm `form_core` and `treat_core` are present (dependency-w09-r12)
- **Tuning Workflow**: Needs verified prerequisites for `activate_joint`, `shape_joint`, and `calibrate_bench` (dependency-w09-r07)
- **Delivery Sequence**: Must complete all intermediate steps before using `deliver` (dependency-w09-r09)

## Execution Checklist
1. **Confirm Treated Core**  
   - Check starting_stock contains `output:treat_core` via `inspect`

2. **Form Core**  
   - Execute `form_core` when `treat_core` is confirmed available  
   - Verify `output:form_core` appears in `available_outputs` via `inspect`

3. **Shape Joint**  
   - Confirm `form_core` and `treat_core` are available  
   - Execute `shape_joint`  
   - Verify `output:shape_joint` via `inspect`

4. **Assemble Unit**  
   - Ensure `form_core` and `shape_joint` are complete  
   - Execute `assemble_unit`  
   - Verify `output:assemble_unit` via `inspect`

5. **Calibrate Bench**  
   - Execute `calibrate_bench` before tuning  
   - Verify `output:calibrate_bench` via `inspect`

6. **Tune Unit**  
   - Confirm `assemble_unit` and `calibrate_bench` are complete  
   - Execute `tune_unit`  
   - Verify `output:tune_unit` via `inspect`

7. **Package Unit**  
   - Ensure all prior steps are complete  
   - Execute `package_unit`  
   - Verify `output:package_unit` via `inspect`

8. **Deliver Product**  
   - Confirm all required outputs (`assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are available  
   - Use `deliver` tool to submit for delivery acceptance

## Cautions
- **Prerequisite Checks**: Always verify `inspect` reports before executing new steps
- **Work Unit Management**: Monitor remaining work units (24 available) to avoid exceeding limits
- **Call Limits**: Track remaining calls (32 available) to ensure submission is completed within limits
- **No Redundancy**: Skip steps if their outputs are already confirmed in `available_outputs`
- **Order Sensitivity**: Maintain sequence to avoid missing prerequisites (e.g., calibrate_bench before assemble_unit)

Current observations and environment feedback always override this skill.