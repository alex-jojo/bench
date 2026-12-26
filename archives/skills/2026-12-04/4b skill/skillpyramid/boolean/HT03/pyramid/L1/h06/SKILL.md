---
name: HT-ht03-h06
description: |
  Selects Songting Hotel based on meeting time and arrival criteria, with reuse of train-arrival-hotel-selection when applicable.
---

# HT-ht03-h06: Hotel Selection with Train Override

## Purpose  
Selects Songting Hotel based on meeting time and arrival criteria, with reuse of train-arrival-hotel-selection when applicable.

## When to Use  
- Condition **a** (meeting before 09:00) is true.  
- Condition **b** (train route) is true, triggering reuse of train-arrival-hotel-selection.  

## Inputs / Expected Context  
- Lead guest's final intercity leg (train, bus, flight, or car).  
- Check-in date and time, meeting time, and visit status.  

## Workflow  
1. Check if **b** (train route) is true.  
   - If true: [reuse skill: train-arrival-hotel-selection | when: train route | provides: Hechuan Hotel]  
2. If **b** is false, evaluate **a** (meeting before 09:00).  
   - If **a** is true: Select Songting Hotel.  
   - If **a** is false, check **d** (arrival at or after 22:00).  
     - If **d** is true: Select Songting Hotel.  
     - If **d** is false, check **e** (first visit).  
       - If **e** is true: Select Songting Hotel.  
       - If **e** is false: Check **f** (at least two people).  
         - If **f** is true: Select Songting Hotel.  
         - If **f** is false: Select Qinglan Hotel.  

## Verification  
- Confirm lead guest's final intercity leg type (train, bus, etc.).  
- Validate hotel selection matches conditions (a, b, d, e, f).  

## Constraints / Guardrails  
- Only applies when **b** is false (train route not applicable).  
- Overrides other conditions (a, d, e, f) only when **b** is true.  

## Output  
**Songting Hotel** (when **a** is true and **b** is false), or **Hechuan Hotel** (when **b** is true).
