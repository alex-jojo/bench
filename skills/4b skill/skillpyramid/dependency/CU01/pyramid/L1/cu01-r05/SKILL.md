---
name: dependency-cu01-cu01-r05
description: |
  Delegate sequential component installation to a predefined workflow for achieving glyph_ready
---

# Delegate Sequential Component Installation

## Purpose  
Use a standardized workflow to install components in the required sequence for achieving glyph_ready.

## When to Use  
When installing glyph requires runtime to be installed first, and the sequential-component-installation skill is available.

## Inputs / Expected Context  
- `available_outputs` containing pre-installed components  
- `required_output` set to `glyph_ready`  
- `starting_stock` with initial component states  

## Workflow  
[reuse skill: sequential-component-installation | when: required_output is glyph_ready | provides: predefined sequence of installations]  
1. The sequential-component-installation skill handles the installation of components in the order: runtime → glyph.  
2. Verify that `glyph_ready` is confirmed in `available_outputs` after the sequence completes.  

## Verification  
- `glyph_ready` is present in `available_outputs`.  
- The installation sequence was executed without voiding the image.  

## Constraints / Guardrails  
- The sequence is executed only when `runtime` is already installed.  
- Submit only when `glyph_ready` is confirmed.  

## Output  
Components installed in sequence (runtime → glyph), with `glyph_ready` confirmed.
