---
name: dependency-w02-r13
description: |
  Enforces form_core prerequisite for assemble_unit through sequential validation
---

### Core Formation as a Prerequisite for Assembly  

## Purpose  
Enforces strict dependency between form_core and assemble_unit, ensuring core formation completes before assembly can proceed.  

## When to Use  
For work orders requiring **form_core** (formed core output) as a prerequisite for **assemble_unit** execution, where sequential processing is mandated by acceptance rules.  

## Inputs / Expected Context  
- Starting stock containing **treat_core**, **calibrate_bench**, **shape_joint**, and **activate_joint** outputs  
- Availability of **form_core** output from core-forming station  
- Access to inspection tools for verifying prerequisite completion  
- Defined sequence requiring **form_core** before **assemble_unit**  

## Workflow  
1. [reuse skill: sequential-prerequisite-validation | when: form_core missing | provides: dependency enforcement]  
2. Validate starting stock contains **treat_core** and other prerequisites  
3. Execute **form_core** if not already present in available_outputs  
4. Confirm **form_core** is available before initiating **assemble_unit**  
5. Use inspection to verify **form_core** presence and dependency chain integrity  
6. Proceed to **assemble_unit** only after successful prerequisite validation  

## Verification  
- Confirm **form_core** appears in available_outputs before **assemble_unit** execution  
- Ensure no missing_processing_prerequisite errors occur during dependency validation  
- Validate sequential execution order matches defined prerequisites  

## Constraints / Guardrails  
- **Strict Dependency Enforcement**: **assemble_unit** fails if **form_core** is missing  
- **No Parallel Execution**: **form_core** must complete before **assemble_unit** can start  
- **Premature Submission**: Submitting without complete outputs results in rejection  
- **Dynamic Dependencies**: Acceptance rules may require additional outputs beyond the sequence  

## Output  
A validated sequence of processed outputs meeting the target's acceptance criteria, ready for submission
