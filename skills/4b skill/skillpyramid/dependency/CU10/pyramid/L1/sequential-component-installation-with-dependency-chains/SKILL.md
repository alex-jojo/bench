---
name: sequential-component-installation-with-dependency-chains
description: |
  A procedural framework for installing components in a defined sequence, ensuring dependencies are resolved before each step, and submitting when the required output is fully achieved.
---

# Sequential Component Installation with Dependency Chains  

## Purpose  
A procedural framework for installing components in a defined sequence, ensuring dependencies are resolved before each step, and submitting when the required output is fully achieved.  

## When to Use  
- When components must be installed in a specific order to meet a required output.  
- When dependencies between components are critical to success.  
- When submission is contingent on the finalization of a required output.  

## Inputs / Expected Context  
- A list of required outputs.  
- A sequence of components to install, with explicit dependencies.  
- Available outputs from prior installations or starting stock.  
- Work units and call limits.  

## Workflow  
1. **Install components in sequence**: Begin with prerequisites, ensuring each installation step is valid (no missing prerequisites).  
2. **Track available outputs**: Verify that each installed component produces the expected output in `available_outputs`.  
3. **Submit when ready**: Finalize the order only after all required outputs are explicitly present in `available_outputs`.  
4. **Handle failures**: If an installation fails due to missing prerequisites, void the image and end the order.  

## Verification  
- Confirm that all required outputs are present in `available_outputs` before submission.  
- Validate that no component was installed with missing prerequisites (e.g., `missing_processing_prerequisite` errors).  
- Ensure submission occurs only after the final required output is ready.  

## Constraints / Guardrails  
- **Dependency order**: Install components in a sequence that satisfies all prerequisites.  
- **Single-use installation**: No component may be reinstalled or installed with missing prerequisites.  
- **Resource limits**: Respect work units and call limits to avoid irreversible failures.  
- **Submission trigger**: Submit only when all requested outputs are explicitly ready.  

## Output  
A finalized installation with all required outputs achieved through sequential component installation, adhering to dependency rules and submission conditions.
