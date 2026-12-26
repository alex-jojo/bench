# Product Solis Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-solis by executing joint activation/shaping, unit assembly, tuning, and packaging workflows using the pre-existing treated core stock.

## Possible Strategies
1. Use existing treated core stock to bypass core preparation steps
2. Execute joint activation and shaping to meet product-solis acceptance rules
3. Sequence assembly, tuning, and packaging to complete the product
4. Submit via finish_work_order when all required outputs are available

## Retrieved Lessons
- **dependency-w04-r01**: Confirms treated core is a prerequisite for joint operations
- **dependency-w04-r10**: Establishes joint activation/shaping as critical steps
- **dependency-w04-r15**: Validates tuning as a required post-assembly step
- **dependency-w04-r04**: Demonstrates submission via finish_work_order when product-solis criteria are met

## Execution Checklist
1. **Verify treated core availability** (already present in starting stock)
2. **Execute activate_joint** to produce `output:activate_joint`
3. **Execute shape_joint** using activated joint to produce `output:shape_joint`
4. **Execute assemble_unit** with shaped joint to produce `output:assemble_unit`
5. **Execute tune_unit** to produce `output:tune_unit`
6. **Execute package_unit** to produce `output:package_unit`
7. **Inspect available_outputs** to confirm all required outputs are present
8. **Submit via finish_work_order** when all product-solis acceptance criteria are met

## Cautions
- Ensure work units (24 available) are sufficient for all processing steps
- Verify all outputs are available before submission
- Do not skip packaging steps as they are required for product-solis acceptance
- Monitor remaining calls (32 available) to avoid exceeding limits
- Confirm submission tool is `finish_work_order` as specified in the work order
Current observations and environment feedback always override this skill.