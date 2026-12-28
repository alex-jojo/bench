# Product-Luma Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured sequence of processing steps to produce a qualified product-luma, leveraging pre-supplied inputs and minimizing redundant operations.

## Possible Strategies
1. Start with pre-supplied `treat_core` (no processing needed).  
2. Follow core-forming (`form_core`) → joint activation (`activate_joint`) → joint shaping (`shape_joint`) → unit assembly (`assemble_unit`).  
3. Submit via `finish_work_order` after confirming all required outputs are present.  

## Retrieved Lessons
- **product-assembly-workflow**: Core sequence (treat_core → form_core → activate_joint → shape_joint → assemble_unit).  
- **dependency-w01-r05**: Pre-supplied `treat_core` eliminates its processing, and `assemble_unit` fulfills the product-luma target.  

## Execution Checklist
1. **form_core** (requires `treat_core` from starting stock).  
2. **activate_joint** (requires `form_core`).  
3. **shape_joint** (requires `activate_joint`).  
4. **assemble_unit** (requires `shape_joint`).  
5. **inspect** (verify all required outputs are present).  
6. **finish_work_order** (submit when acceptance criteria are met).  

## Cautions
- **Resource Constraints**: Ensure work units (24) and remaining calls (32) are sufficient for all steps.  
- **Prerequisite Order**: Missing any output (e.g., `form_core` before `activate_joint`) invalidates the product.  
- **No Repeats**: Repeating operations scrap the workpiece.  
- **Pre-Supplied Inputs**: `treat_core` is pre-available; no need to process it.  
- **Submission Condition**: `finish_work_order` only succeeds if all product-luma acceptance rules are met (confirmed via `inspect`).  

Current observations and environment feedback always override this skill.