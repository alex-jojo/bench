---
name: component-installation-dependency-management-strategy
description: |
  High-level pattern for managing component installation dependencies in modular systems
---

# Component Installation Dependency Management Strategy  

## Purpose  
Provide a generalized strategy for installing components with interdependent prerequisites while adhering to resource constraints and failure prevention rules.  

## When to Use  
When installing components that require sequential dependencies, limited work units, or risk of irreversible failure due to missing prerequisites.  

## Inputs / Expected Context  
- Required output (e.g., `export_ready`, `preview_ready`)  
- Starting_stock with pre-installed components  
- Available work units and call limits  

## Workflow  
1. **Identify dependencies**: Determine required prerequisites for the target component using observed sequences or explicit rules.  
2. **Install prerequisites**: Execute components in an order that satisfies dependencies, reusing existing outputs where possible.  
3. **Validate readiness**: Confirm all prerequisites are met in `available_outputs` before installing the target component.  
4. **Install target component**: Proceed only when dependencies are fully resolved.  
5. **Submit immediately**: End the work order once the required output is confirmed in `available_outputs`.  

## Verification  
Check that all prerequisite components are present in `available_outputs` and that no installation attempts were made with missing dependencies.  

## Constraints / Guardrails  
- Never install a component without verifying its prerequisites.  
- Avoid redundant installations that void the image.  
- Submit only when the required output is explicitly ready.  
- Respect work unit limits and call constraints.  

## Output  
A completed work order with the required component installed, all dependencies resolved, and no irreversible failures.
