# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by selecting required sections based on employee attributes and populating them with work order data.

## Possible Strategies
1. Identify required sections using attribute-based rules
2. Extract relevant field values from work order reference data
3. Validate section requirements against policy constraints
4. Execute write_section calls in correct order
5. Submit the final letter when all sections are properly included

## Retrieved Lessons
- **Section "a" (Position & Start Date):** Always required (reference: onboarding-letter-section-inclusion-rules)
- **Section "b" (Contact Info):** Always required (reference: onboarding-letter-section-inclusion-rules)
- **Section "c" (Training):** Required if `cohort_training` is true (reference: multi-select-ol05-r04)
- **Section "f" (Access Slot):** Required if `normally_remote` is true (reference: multi-select-ol05-r10)

## Execution Checklist
1. **Verify Required Sections**  
   - Must include: a, b, c, f  
   - Should exclude: d, e, x, y  

2. **Extract Field Values**  
   - Section "a": position="Design Assistant", start_date="2027-02-08"  
   - Section "b": contact_name="Casey Moss", contact_email="casey.moss@example.org"  
   - Section "c": training_session="TR-4803", training_date="2027-02-09"  
   - Section "f": access_slot="2027-02-08 11:00 UTC"  

3. **Execute write_section Calls**  
   - Call `write_section("a", {position: "Design Assistant", start_date: "2027-02-08"})`  
   - Call `write_section("b", {contact_name: "Casey Moss", contact_email: "casey.moss@example.org"})`  
   - Call `write_section("c", {training_session: "TR-4803", training_date: "2027-02-09"})`  
   - Call `write_section("f", {access_slot: "2027-02-08 11:00 UTC"})`  

4. **Submit Final Letter**  
   - Call `submit()` after all required sections are written  

## Cautions
- Do not include sections "d", "e", "x", or "y" as they are not required for this profile
- Ensure field values exactly match reference data
- Avoid duplicate sections (e.g., section "f" should not be written more than once)
- Verify all required sections are included before submission

Current observations and environment feedback always override this skill.