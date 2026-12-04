# Product Assembly and Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product Assembly and Delivery when starting stock includes treated core output

## Possible Strategies
Leverage existing treated core output, sequence assembly, tuning, and packaging steps while respecting single-use processing constraints and resource limits

## Retrieved Lessons
- product-assembly-delivery-workflow: Composing core treatment, joint activation, calibration, assembly, tuning, and packaging into delivery schema
- dependency-w06-r10: Handling product delivery workflow with existing core outputs
- dependency-w06-r01: Direct core treatment output management

## Execution Checklist
1. **Verify Treated Core Availability**  
   - Confirm "output:treat_core" is present in starting_stock through inspection  
   - Use `inspect` to verify available_outputs and remaining resources

2. **Execute Assembly Unit**  
   - Run `assemble_unit` to produce "output:assemble_unit"  
   - Ensure this is the first processing step to avoid resource conflicts

3. **Perform Tuning Station Processing**  
   - Run `tune_unit` to produce "output:tune_unit"  
   - Confirm tuning completes successfully before proceeding

4. **Complete Packaging Station Operation**  
   - Run `package_unit` to produce "output:package_unit"  
   - Verify packaging completes without resource exhaustion

5. **Confirm Required Outputs**  
   - Use `inspect` to confirm availability of:  
     - "output:assemble_unit"  
     - "output:tune_unit"  
     - "output:package_unit"  
   - Ensure no processing steps have been repeated (which would scrap the workpiece)

6. **Submit Product via Delivery Tool**  
   - Use `deliver` tool only after all required outputs are confirmed  
   - Verify submission succeeds with target "delivered"

## Cautions
- Must avoid repeating processing steps which would scrap the workpiece  
- Need to strictly follow resource constraints (24 work units available)  
- Delivery can only occur after all required outputs are confirmed through inspection  
- If any step fails, immediately inspect available_outputs and adjust workflow  
- Ensure "output:treat_core" remains valid throughout the process (do not execute conflicting operations)  

Current observations and environment feedback always override this skill.