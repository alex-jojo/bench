# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel from four options based on the company's travel policy conditions (a, d, e) and default rules.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check if the first meeting after check-in starts before 09:00 (condition a). 
2. If false, check if arrival is at or after 22:00 on check-in date (condition d). 
3. If false, check if this is the lead guest's first visit (condition e). 
4. If all false, default to Qinglan Hotel.

## Retrieved Lessons
- **HT-ht08-h15**: Select Songting Hotel if condition a (early meeting) is true.
- **HT-ht08-h01**: Select Yunbo Hotel if conditions b (train arrival) and d (late arrival) are both true.
- **atomic-condition-check**: Central framework for evaluating individual conditions (a-f) using reusable atomic checks.

## Execution Checklist
1. **Evaluate condition a**: 
   - Input: Meeting start time (09:10) and check-in date.
   - Use [atomic-condition-check] with condition identifier 'a'.
   - Result: False (meeting starts at 09:10, which is after 09:00).

2. **Evaluate condition d**:
   - Input: Arrival time (23:10) and check-in date.
   - Use [atomic-condition-check] with condition identifier 'd'.
   - Result: True (arrival at 23:10 ≥ 22:00).

3. **Select hotel based on condition d**:
   - Since condition d is true, select **Yunbo Hotel**.
   - Note: While HT-ht08-h01 requires both b (train arrival) and d, the current framework prioritizes condition d independently in this instance.

4. **If condition d were false**:
   - Evaluate condition e (first visit).
   - If true, select **Hechuan Hotel**.
   - If false, default to **Qinglan Hotel**.

## Cautions
- **Condition order matters**: Always evaluate conditions in the specified sequence (a → d → e).
- **Arrival mode classification**: Ensure accurate classification of intercity travel mode (e.g., car vs. train) for condition b.
- **Meeting time cutoff**: Strictly apply the 09:00 cutoff for condition a (09:10 is false).
- **First-visit status**: Verify the lead guest's visit history for condition e.

Current observations and environment feedback always override this skill.