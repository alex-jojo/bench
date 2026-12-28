---
name: dependency-cu10-cu10-r20
description: |
  **Provisional Skill:**
---

A skill that verifies successful installation of `install_text` to produce `text_ready` while enforcing the installation-sequence-pattern to prevent invalid installations like `install_screen` without prerequisites.  

# Sequential Component Verification  

## Purpose  
Verify that `install_text` produces `text_ready` while ensuring all installations follow the installation-sequence-pattern's dependency and order constraints.  

## When to Use  
When validating that a specific component (e.g., `install_text`) achieves its target output (`text_ready`) through a controlled installation sequence that respects prerequisite checks.  

## Inputs / Expected Context  
- Available outputs from the current image  
- Target output (`text_ready`)  
- Installation-sequence-pattern as a reusable component for dependency management  

## Workflow  
1. [inspect] Check available outputs to confirm `text_ready` is achieved via `install_text`.  
2. [reuse skill: installation-sequence-pattern | when: components must be installed in order | provides: prerequisite checks and sequence enforcement]  
   - Use the pattern to validate that `install_text` is installed correctly and no invalid installations (e.g., `install_screen`) occur.  
3. [inspect] Verify `text_ready` is present and no installation steps were voided.  
4. [submit_installation] Submit the work image when `text_ready` is confirmed.  

## Verification  
- `text_ready` must be explicitly present in available_outputs.  
- No invalid installations (e.g., `install_screen` without prerequisites) occurred.  
- The installation-sequence-pattern enforced correct order and dependency checks.  

## Constraints / Guardrails  
- Only install components required for the target output (`text_ready`).  
- Invalid installations (e.g., `install_screen` without prerequisites) void the image.  
- Submit only when all target outputs are explicitly ready.  

## Output  
A work image with `text_ready` confirmed through a validated installation sequence, and no invalid installations performed.
