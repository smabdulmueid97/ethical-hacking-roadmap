# # Reporting Flow

This diagram uses Mermaid and renders on GitHub. Scope and isolation rules from the README apply to every box shown here.

```mermaid
flowchart LR
 A[Finding] --> B[Impact]
 B --> C[CVSS Score]
 C --> D[Fix Steps]
 D --> E[Retest]
 E --> F[Close or Reopen]
```
