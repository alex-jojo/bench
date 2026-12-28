---
name: assembly-driven-manufacturing
description: |
  A standardized, sequential workflow for assembly-driven manufacturing, ensuring core preparation, joint shaping, assembly, calibration, and packaging in a structured, mandatory sequence.
---

# Assembly-Driven Manufacturing  

## Purpose  
To define a reusable schema for assembly-driven manufacturing, where core components are processed, joints are shaped, and final quality checks are performed in a structured sequence.  

## When to Use  
When a task requires assembling complex products through a series of core processing, joint shaping, and final calibration/packaging steps, with dependencies on intermediate outputs.  

## Inputs / Expected Context  
- Starting stock containing core components (e.g., treated_core, formed_core)  
- Availability of joint activation/shaping tools (e.g., activate_joint, shape_joint)  
- Calibration/packaging tools (e.g., calibrate_bench, package_unit)  
- Acceptance rules requiring sequential completion of core → joint → assembly → calibration → packaging  

## Workflow  
1. **Core Preparation**: Process core components (e.g., treat_core, form_core) to generate required outputs.  
2. **Joint Activation/Shaping**: Activate and shape joints (e.g., activate_joint, shape_joint) using intermediate outputs.  
3. **Assembly**: Combine processed cores and joints via assembly (e.g., assemble_unit).  
4. **Calibration/Quality Check**: Calibrate fixtures (e.g., calibrate_bench) to ensure compliance.  
5. **Final Packaging**: Package completed units (e.g., package_unit) for delivery.  

## Verification  
- All intermediate outputs (core, joint, assembly) must be available in sequence.  
- Final calibration/packaging must be completed before delivery.  

## Constraints / Guardrails  
- Prerequisites must be completed in order; missing steps cause workflow failure.  
- Single-use processing tools cannot be reused after completion.  
- Calibration/packaging are mandatory for final delivery acceptance.  

## Output  
A completed product meeting acceptance criteria through sequential core processing, joint shaping, assembly, and final calibration/packaging.
