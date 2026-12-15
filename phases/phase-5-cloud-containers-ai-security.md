# Phase 5 Cloud Containers and AI Application Security

Apply security testing to cloud apps, containers and LLM features. Plan 8 to 10 weeks at 10 hours each week. Work only in labs you own or training platforms that invite testing.

## Topics

1. Cloud identity, storage permissions, network rules and audit logs in a test account.
2. Docker image layers, container users, secrets handling and vulnerability scanning.
3. LLM app risks from OWASP, prompt injection tests on apps you built, and output handling review.
4. Secret scanning in Git history, dependency review and CI security checks.

## Lab builds

1. Deploy 1 small app in Docker and scan the image before release.
2. Build 1 LLM test set with 50 prompt injection cases for your own app.
3. Add secret scanning and dependency checks to 1 GitHub repository.

## Gate

1. No secret sits in code, images, logs or screenshots.
2. Your LLM app treats model output as untrusted data in every screen.
3. Cloud test resources have budgets, tags and delete dates.

## Defender view

Watch cloud audit logs, container runtime logs and LLM request logs with redacted prompts. Alert on secret use from new locations and sudden token spend.

## Free resources

[Docker documentation](https://docs.docker.com/), [Kubernetes documentation](https://kubernetes.io/docs/home/) and [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/) guide this phase.
