

```markdown
If the email reports a service failure (a = true), prioritize **P0**.  
If the customer's business is affected (b = true) but no service failure (a = false), prioritize **P1**.  
If no workaround is available (c = true) but no service failure (a = false) and customer not affected (b = false), prioritize **P2**.  
If a deadline (d = true), executive sender (e = true), or urgent request (f = true) is present, prioritize **P0**.  
If none of the above conditions are met, default to **P3**.  
```