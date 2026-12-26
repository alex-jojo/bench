---
name: dependency-w11-r01
description: |
  Produce a treated core (output:treat_core) by executing the treat_core operation after prerequisite validation
---

# Treated Core Production with Prerequisite Validation

## Purpose  
Produce a treated core (`output:treat_core`) by executing the `treat_core` operation after confirming no prior processing exists on the starting stock through prerequisite validation.

## When to Use  
When the starting stock has no prior processing (empty `starting_stock`) and the target is `output:treat_core`.

## Inputs / Expected Context  
- Current `available_outputs` (from `inspect`)  
- Confirmation that `starting_stock` is empty (no prior processing)  
- No conflicting outputs from prior operations  

## Workflow  
1. Use `inspect` to read `available_outputs` and confirm the current state of the workpiece.  
2. [reuse skill: validate-processing-prerequisites | when: starting_stock is empty | provides: prerequisite validation for treat_core]  
3. If validation confirms no prior processing:  
   - Execute `treat_core` to produce `output:treat_core`.  
4. Reinspect to confirm `output:treat_core` is available and no redundant operations were executed.  

## Verification  
- Confirm that `output:treat_core` is explicitly listed in `available_outputs` after inspection.  
- Ensure `validate-processing-prerequisites` was executed before `treat_core` to prevent redundant operations.  
- Verify that no prior processing steps (e.g., `form_core`, `calibrate_bench`) were erroneously executed.  

## Constraints / Guardrails  
- Do not execute `treat_core` without first validating that `starting_stock` is empty via `validate-processing-prerequisites`.  
- Repeating `treat_core` after `output:treat_core` exists will irreversibly scrap the workpiece.  
- Prerequisite validation must occur before `treat_core` to ensure compliance with acceptance rules.  

## Output  
A confirmed `output:treat_core` produced after prerequisite validation confirms starting stock had no prior processing, enabling safe execution without irreversible failure.
