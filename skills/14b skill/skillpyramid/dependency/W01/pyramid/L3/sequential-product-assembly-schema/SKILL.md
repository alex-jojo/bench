---
name: sequential-product-assembly-schema
description: |
  High-level framework for sequential product assembly with interdependent output requirements
---

# Sequential Product Assembly Schema  

## Purpose  
Define the abstract task structure for assembling products through a fixed sequence of core treatment/forming, joint activation/shaping, calibration, assembly, tuning, and packaging, where each step depends on prior outputs and acceptance rules.  

## When to Use  
Apply when the target product requires sequential processing with interdependent outputs, such as product-luma, product-nova, or similar complex assemblies that mandate specific output dependencies.  

## Inputs / Expected Context  
- Starting stock containing foundational outputs (e.g., `output:treat_core`, `output:form_core`, `output:activate_joint`)  
- Target product specification with defined acceptance rules  
- Acceptance rules specifying required outputs (e.g., `output:package_unit`, `output:assemble_unit`)  

## Workflow  
1. **Core Preparation**: Execute core treatment (`treat_core`) or forming (`form_core`) to generate foundational outputs.  
2. **Joint Processing**: Complete joint activation (`activate_joint`) and shaping (`shape_joint`) to prepare joints.  
3. **Fixture Calibration**: Run `calibrate_bench` to ensure fixture readiness.  
4. **Assembly**: Use `assemble_unit` to combine components.  
5. **Post-Assembly Processing**: Execute tuning (`tune_unit`) and packaging (`package_unit`) for final preparation.  
6. **Submission**: Use `finish_work_order` or `deliver` after all required outputs are available.  

## Verification  
- Confirm all outputs in the product's acceptance rule are present (e.g., `output:form_core`, `output:shape_joint`, `output:package_unit`).  
- Ensure no repeated operations (single-use processing).  

## Constraints / Guardrails  
- Steps must be completed in sequence; skipping or reordering may fail acceptance.  
- Product-specific variations exist (e.g., product-luma may omit packaging, product-nova requires it).  
- Starting stock must include prerequisites (e.g., `output:treat_core` for product-luma).  

## Output  
A completed product meeting the target's acceptance rules, with all required outputs generated in sequential order according to interdependent dependencies.
