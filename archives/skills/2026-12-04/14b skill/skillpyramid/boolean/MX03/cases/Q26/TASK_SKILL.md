# Email Priority Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using organizational rules that prioritize explicit urgency, executive requests, and service impact.

## Possible Strategies
Evaluate conditions in order: 
1. Check for executive-urgent override (e AND f)
2. Assess workaround availability (¬c) and urgency (d/f)
3. Default to P3 if no conditions apply

## Retrieved Lessons
- **executive-urgent-action-p0**: P0 is assigned when sender is an executive (e) and explicitly requests urgent action (f)
- **MX-mx03-h07**: If workaround is available (¬c) and urgency (d/f) exists, check if business is affected (b) and no workaround (c) to determine P1/P3
- **MX-mx03-h04**: P0 is assigned if no workaround (c) or executive-urgent conditions apply

## Execution Checklist
1. Check if sender is an executive (e) and explicitly requests urgent action (f)
   - If true, assign P0 immediately
2. If not, check if workaround is available (¬c) and urgency exists (d/f)
   - If true, check if business is affected (b) and no workaround (c)
     - If both true, assign P1
     - If not, assign P3
3. If none of the above apply, assign P3

## Cautions
- Executive-urgent conditions (e AND f) override all other rules
- Ensure sender role (e) is correctly identified (e.g., "Project Specialist" is not an executive)
- Default to P3 if no conditions are met, even with explicit urgency (f) when e is false

Current observations and environment feedback always override this skill.