# # Testing Flow With Authorisation Gate

This diagram uses Mermaid and renders on GitHub. Scope and isolation rules from the README apply to every box shown here.

```mermaid
flowchart TD
 A[Written Scope] --> B{Permission Clear}
 B -->|No| C[Stop]
 B -->|Yes| D[Lab Test]
 D --> E[Evidence]
 E --> F[Defender Log Review]
 F --> G[Report and Retest]
```
