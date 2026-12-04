---
name: valve-comparison-adjustment-pattern
description: |
  Abstract pattern for deterministic water level changes based on valve-comparison states
---

# Valve-Driven Water Level Adjustment Based on Tank Comparisons  

## Purpose  
Define a general framework for predicting water level changes when a valve is opened, based on the comparison (HIGH, EQUAL, LOW) between its assigned tanks.  

## When to Use  
When a single valve is opened, and the water levels of its assigned tanks are compared to determine deterministic adjustments to all tanks.  

## Inputs / Expected Context  
- Current water levels of tanks A, B, C, D  
- The valve to open (V1, V2, or V3)  
- Predefined rules for how each valve affects tank levels based on comparison states (HIGH, EQUAL, LOW)  

## Workflow  
1. **Identify the valve's assigned tanks**:  
   - V1: A-B  
   - V2: B-C  
   - V3: C-D  

2. **Compare the left and right tanks of the valve**:  
   - Determine if the left tank is **HIGH** (>), **EQUAL** (=), or **LOW** (<) compared to the right tank.  

3. **Apply the valve's predefined level adjustments**:  
   - Use the specific rules for the valve and comparison state to compute changes for all tanks.  

4. **Clamp negative levels to zero**:  
   - Ensure no tank level falls below zero after adjustments.  

5. **Update all tank levels simultaneously**:  
   - Apply all changes at once, as per the valve's deterministic rules.  

## Verification  
- Confirm that the changes align with the valve's predefined rules for the observed comparison state.  
- Ensure no tank level is negative after adjustments.  

## Constraints / Guardrails  
- Only one valve is active per action.  
- Changes are deterministic and depend solely on the comparison state of the assigned tanks.  
- Negative levels are clamped to zero.  
- Rules for untested comparison states are not assumed and require further validation.  

## Output  
A new set of water levels for tanks A, B, C, D after applying the valve's adjustments based on the comparison state of its assigned tanks.
