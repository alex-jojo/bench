

The skill is to determine the team based on the presence of specific directory components and file extensions. The team is **@example/sdk-tooling** if the path contains **'custom'** or **'generated'** in any directory. If the path is in **sdk/src/payments/** or **sdk/tests/payments/** (condition a), the team is **@example/payments**. For paths in **sdk/tests/** (condition b), the team is **@example/quality** if **'generated'** is present, otherwise **@example/core**. If none of these apply, default to **@example/core**. Unresolved alternatives include cases where **'generated'** appears in **sdk/tests/** but maps to different teams (e.g., **quality** vs. **sdk-tooling**). 

**Instance-specific guidance**:  
- Prioritize **'custom'** and **'generated'** in paths for **@example/sdk-tooling**.  
- Use **'payments'** directory (a) to map to **@example/payments**.  
- For **sdk/tests/** paths, default to **@example/quality** if **'generated'** is present, otherwise **@example/core**.  
- Resolve conflicts by checking for **'custom'** in paths for **@example/sdk-tooling**.