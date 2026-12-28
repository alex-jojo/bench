# Product-Luma Processing Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured, sequential workflow for transforming raw materials into finished products through core treatment, shaping, calibration, assembly, and packaging, with specific focus on producing a qualified product-luma.

## Possible Strategies
Follow the dependency chain of core-forming → core-treatment → assembly → joint-shaping → joint-activation → tuning → packaging, then submit via finish_work_order. However, in cases where product-luma acceptance rules only require form_core and assemble_unit (as observed in dependency-w09-r05), those steps alone may suffice.

## Retrieved Lessons
- **product-processing-workflow**: Sequential core processing with interdependent outputs.
- **sequential-core-processing-workflow**: Required step ordering to ensure interdependent outputs.
- **dependency-w09-r05**: Form_core and assemble_unit are sufficient for product-luma acceptance when starting_stock is empty.
- **dependency-w09-r03**: Activate_joint is required if joint-related outputs are needed, but not in this case.

## Execution Checklist
1. **Form Core**: Run `form_core` to shape the core material into a usable form.  
2. **Treat Core**: Run `treat_core` to prepare the core for assembly.  
3. **Assemble Unit**: Run `assemble_unit` to combine core and joint components.  
4. **Verify Outputs**: Use `inspect` to confirm `form_core` and `assemble_unit` are complete and meet acceptance criteria.  
5. **Submit**: Use `finish_work_order` to submit the product for acceptance, as no further steps (e.g., joint-shaping, tuning, packaging) are required for product-luma.

## Cautions
- Missing any prerequisite output (e.g., `form_core` or `assemble_unit`) will invalidate the final product.  
- Work units must be managed carefully to avoid exceeding limits.  
- If `inspect` reveals hidden dependencies (e.g., calibration or joint activation), those steps must be included.  
- Always verify outputs with `inspect` before submission to ensure compliance with acceptance rules.  

Current observations and environment feedback always override this skill.