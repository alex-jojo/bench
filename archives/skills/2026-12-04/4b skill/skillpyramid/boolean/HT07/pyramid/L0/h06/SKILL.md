---
name: HT-ht07-h06
description: |
  The correct hotel is **Songting Hotel** due to condition **e** (first visit) being true. Here's the reasoning:
---

The correct hotel is **Songting Hotel** due to condition **e** (first visit) being true. Here's the reasoning:

1. **Condition e** is true: The lead guest is visiting the city for the first time. This is explicitly stated in the input. Since conditions are evaluated in order, **e** is the first true condition, overriding others.  
2. **Mapping to hotels**: The three conditions (e, b, f) and default (d) correspond to the four hotels. When **e** is true, the hotel is **Songting Hotel** (as confirmed by the correct feedback).  
3. **Unresolved alternatives**: Conditions **b** (train arrival) and **f** (multiple travelers) are also true but are not prioritized because **e** is evaluated first. The default (d) is not triggered here.  

**Skill**: If the lead guest is visiting the destination for the first time (**e** is true), select **Songting Hotel**. This is the first true condition in the evaluation order.  
**Instance-specific guidance**: Always check **e** first. If true, Songting Hotel is the required choice. Other conditions (e.g., train arrival, group size) are secondary unless **e** is false.
