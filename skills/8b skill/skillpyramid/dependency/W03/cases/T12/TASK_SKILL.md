# Product-Luma Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma using pre-existing core and joint components, executing only the missing processing steps required for product acceptance.

## Possible Strategies
1. **Verify Pre-Existing Components**: Confirm availability of formed_core, calibrated_fixture, activated_joint, and treated_core from starting stock.
2. **Execute Missing Steps**: Perform shape_joint to prepare the joint, then assemble_unit to integrate all components.
3. **Final Submission**: Use finish_work_order to submit the completed product-luma once all required outputs are achieved.

## Retrieved Lessons
- **Core and Joint Preparation**: Shape the joint (shape_joint) before assembling (dependency-w03-r09). 
- **Sequential Processing**: Assemble_unit requires shaped_joint, formed_core, treated_core, and activated_joint (dependency-w03-r05). 
- **Submission Validity**: Use finish_work_order only after completing all required outputs for product-luma acceptance (dependency-w03-r10).

## Execution Checklist
- **Step 1**: Run `shape_joint` to produce shaped_joint (required for assemble_unit).  
- **Step 2**: Run `assemble_unit` using shaped_joint, formed_core, treated_core, and activated_joint.  
- **Step 3**: Confirm all required outputs (assemble_unit) are available via `inspect`.  
- **Step 4**: Submit the product-luma using `finish_work_order` when acceptance criteria are met.  

## Cautions
- Avoid redundant processing of pre-existing components (e.g., form_core or treat_core are already present).  
- Ensure shape_joint is completed before assemble_unit to meet product-luma acceptance rules.  
- Do not use `deliver` for product-luma; use `finish_work_order` as specified in the submission tool.  
Current observations and environment feedback always override this skill.