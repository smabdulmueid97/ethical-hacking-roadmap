# # AI App Threat Model

This diagram uses Mermaid and renders on GitHub. Scope and isolation rules from the README apply to every box shown here.

```mermaid
flowchart TD
 U[User] --> APP[LLM App]
 APP --> M[Model API]
 APP --> DB[(App Data)]
 APP --> OUT[Screen Output]
 T[Untrusted Prompt Text] --> APP
 S[Secrets in Env] --> APP
 APP --> LOG[Redacted Logs]
```
