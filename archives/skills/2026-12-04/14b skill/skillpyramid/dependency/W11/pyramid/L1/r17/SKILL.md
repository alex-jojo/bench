---
name: dependency-w11-r17
description: |
  Packaging-Station Output Dependency with Prerequisite Validation
---

# Packaging-Station Output Dependency

## Purpose  
Ensure the packaging-unit processing step meets all prerequisites by delegating validation to a shared atomic capability.

## When to Use  
Before executing `package_unit` when dependencies (e.g., `tune_unit`, `assemble_unit`) are suspected but unconfirmed.

## Inputs / Expected Context  
- Current `available_outputs` (from `inspect`)  
- Known dependencies for `package_unit` (e.g., `tune_unit`, `assemble_unit`, `shape_joint`)  
- Starting stock status (e.g., presence of `form_core`, `treat_core`)

## Workflow  
1. [reuse skill: validate-processing-prerequisites | when: before executing package_unit | provides: confirmed prerequisites]  
2. Proceed with `package_unit` execution after validation confirms readiness.  

## Verification  
- Confirm `validate-processing-prerequisites` reports all `package_unit` dependencies (e.g., `tune_unit`, `assemble_unit`) are explicitly present in `available_outputs`.  
- Ensure no redundant operations are executed (e.g., no repeated `form_core` calls).  

## Constraints / Guardrails  
- Do not execute `package_unit` without explicit confirmation from `validate-processing-prerequisites`.  
- Avoid repeating prior processing steps (e.g., `form_core`, `treat_core`) to prevent workpiece scrapping.  

## Output  
Confirmed readiness to execute `package_unit` with all prerequisites (e.g., `tune_unit`, `assemble_unit`) explicitly validated and available.
