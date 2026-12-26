# Product Delivery Qualification Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute sequential processing steps with prerequisites to manufacture and deliver a product when starting stock contains an activated joint but lacks other required components.

## Possible Strategies
1. Confirm starting stock contains activated joint output
2. Perform core formation and treatment steps
3. Shape the joint and assemble the unit
4. Calibrate fixtures and tune the product
5. Package the completed unit
6. Submit via delivery tool after all acceptance criteria are met

## Retrieved Lessons
- **product-assembly-delivery-workflow**: Confirms sequential processing order (form_core → treat_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit) with explicit dependency checks
- **dependency-w08-r07**: Demonstrates efficient use of pre-existing outputs (activated joint) while avoiding redundant processing
- **dependency-w08-r03**: Highlights the importance of monitoring work unit consumption (1 unit per operation) and minimizing calls

## Execution Checklist
1. **Verify Starting Stock**  
   - Use `inspect` to confirm `output:activate_joint` is present in starting_stock

2. **Core Formation**  
   - Execute `form_core` (consumes 1 work unit)  
   - Confirm `output:form_core` appears in available_outputs

3. **Core Treatment**  
   - Execute `treat_core` (consumes 1 work unit)  
   - Confirm `output:treat_core` appears in available_outputs

4. **Joint Shaping**  
   - Execute `shape_joint` (consumes 1 work unit)  
   - Confirm `output:shape_joint` appears in available_outputs

5. **Unit Assembly**  
   - Execute `assemble_unit` (consumes 1 work unit)  
   - Confirm `output:assemble_unit` appears in available_outputs

6. **Fixture Calibration**  
   - Execute `calibrate_bench` (consumes 1 work unit)  
   - Confirm `output:calibrate_bench` appears in available_outputs

7. **Product Tuning**  
   - Execute `tune_unit` (consumes 1 work unit)  
   - Confirm `output:tune_unit` appears in available_outputs

8. **Packaging**  
   - Execute `package_unit` (consumes 1 work unit)  
   - Confirm `output:package_unit` appears in available_outputs

9. **Final Inspection**  
   - Use `inspect` to verify all required outputs are present:  
     `output:form_core`, `output:treat_core`, `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit`

10. **Delivery Submission**  
    - Execute `deliver` tool to complete work order  
    - Confirm no remaining processing steps are required

## Cautions
- **Avoid Redundancy**: Repeating any completed operation (e.g., re-running `form_core`) will permanently scrap the workpiece
- **Resource Monitoring**: Track remaining work units (initial: 24) to ensure sufficient capacity for all required steps
- **Dependency Validation**: Confirm all prerequisite outputs are available before executing dependent operations
- **Submission Timing**: Only use `deliver` after all acceptance rule outputs are confirmed via inspection
- **Call Efficiency**: Optimize sequence to use minimum calls (target: 8 calls for 7 processing steps + 1 inspection + 1 delivery)

Current observations and environment feedback always override this skill.