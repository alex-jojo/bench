# Product Orion Acceptance Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate all required outputs for product-orion acceptance through sequential tool application, validate prerequisites via inspection, and submit the final product using the designated submission tool.

## Possible Strategies
1. Execute core formation and treatment to create foundational components
2. Assemble unit components using formed core and treated core
3. Tune the assembled unit for final adjustments
4. Validate all required outputs through inspection
5. Submit the completed product-orion for acceptance

## Retrieved Lessons
- **Core Formation**: `form_core` must be executed first to create the foundational core component
- **Core Treatment**: `treat_core` requires the formed core output as input
- **Assembly Dependency**: `assemble_unit` needs both treated core and formed core outputs
- **Tuning Requirement**: `tune_unit` depends on the assembled unit output
- **Submission Protocol**: Use `finish_work_order` when all required outputs are available

## Execution Checklist
1. **Form Core**: Run `form_core` to produce `output:form_core` (1 work unit)
2. **Treat Core**: Run `treat_core` using `output:form_core` as input (1 work unit)
3. **Assemble Unit**: Run `assemble_unit` using `output:treat_core` as input (1 work unit)
4. **Tune Unit**: Run `tune_unit` using `output:assemble_unit` as input (1 work unit)
5. **Inspect Outputs**: Use `inspect` to verify `output:form_core`, `output:treat_core`, `output:assemble_unit`, and `output:tune_unit` are available
6. **Submit Product**: Execute `finish_work_order` to submit product-orion for acceptance

## Cautions
- Ensure all prerequisite outputs are available before executing dependent tools
- Verify resource availability (minimum 4 work units required for core steps)
- Do not repeat completed operations or skip required steps
- Confirm submission tool is `finish_work_order` for product-orion acceptance
- Monitor remaining calls (32 available) to avoid exceeding limits
- Inspect after each processing step to validate intermediate outputs