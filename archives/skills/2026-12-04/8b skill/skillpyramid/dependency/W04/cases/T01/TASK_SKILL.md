# Product-Solis Core and Joint Processing Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-solis by sequentially executing core preparation, joint activation, and shaping steps while managing resource constraints.

## Possible Strategies
1. Execute core preparation to generate `form_core` and `treat_core` from raw materials
2. Activate and shape joints to meet product-solis acceptance rules
3. Verify all required outputs are available before final submission

## Retrieved Lessons
- **Core Preparation**: Must execute `form_core` and `treat_core` when starting stock lacks pre-formed cores (from dependency-w04-r04)
- **Joint Processing**: `activate_joint` → `shape_joint` sequence is critical for product-solis (from dependency-w04-r04)
- **Submission**: Use `finish_work_order` instead of `deliver` for product-solis targets (from dependency-w04-r04)

## Execution Checklist
1. **Core Preparation**:
   - Execute `form_core` to produce `output:form_core` (costs 1 work unit)
   - Execute `treat_core` to produce `output:treat_core` (costs 1 work unit)

2. **Joint Activation**:
   - Execute `activate_joint` using available core outputs (costs 1 work unit)
   - Verify `output:activate_joint` is available via `inspect`

3. **Joint Shaping**:
   - Execute `shape_joint` with activated joint (costs 1 work unit)
   - Confirm `output:shape_joint` availability through `inspect`

4. **Final Submission**:
   - Use `finish_work_order` to submit completed product (costs 0 work units)

## Cautions
- Ensure all core preparation steps complete before joint processing
- Monitor remaining work units (starting at 24, 3 remaining after core steps)
- Avoid repeating completed operations to prevent workpiece scrapage
- Verify `inspect` confirms all required outputs before submission
- This sequence omits optional steps like assembly or packaging, which may be required in alternative configurations

Current observations and environment feedback always override this skill.