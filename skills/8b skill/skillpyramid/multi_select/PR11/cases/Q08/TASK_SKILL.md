# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks for supplier applications using attribute-based Boolean logic and submit findings based on material validity.

## Possible Strategies
1. Identify applicable checks using attribute combinations
2. Inspect required checks to obtain findings and evidence IDs
3. Submit a report with findings and decision based on inspection results

## Retrieved Lessons
- Use attribute-based Boolean logic to determine check applicability
- Always inspect checks even if material defects are found
- Policy rules override intuitive assumptions about check requirements

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Inspect using material handle M1  
   - Always required (no attribute dependency)  

2. **Check B (Account Ownership)**  
   - Inspect using material handle M2  
   - Required due to premium tier and overseas region  

3. **Check D (Platform Payment Authorization)**  
   - Inspect using material handle M4  
   - Required due to platform settlement channel  

4. **Check E (Data Processing Terms)**  
   - Inspect using material handle M5  
   - Required due to personal data access and premium tier  

5. **Submit Report**  
   - Include findings from inspections  
   - Use `approve` if all checks pass, otherwise `request_changes`  

## Cautions
- Some checks require specific material handles (e.g., B requires entity ID comparison)
- Policy rules override intuitive assumptions about check requirements
- Always complete all applicable checks before submitting

Current observations and environment feedback always override this skill.