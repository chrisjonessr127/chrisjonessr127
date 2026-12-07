# Christopher Jones Sr.

**Systems engineering · AWS cloud operations · DevOps**

I spent 16 years at Scientific Games, working my way from computer operator to senior system engineer. I supported real-time lottery systems on call, managed SQL Server Always On availability groups and PostgreSQL clusters, and automated deployments with Ansible, PowerShell and Bash.

I run [MGCJ Labs](https://mgcjlabs.com/), where I build tools for software releases and incident response. I’m looking for a full-time role in systems engineering, cloud operations or DevOps.

[Connect on LinkedIn](https://www.linkedin.com/in/christopher-jones-sr/) · [Verify my AWS Certified CloudOps Engineer – Associate credential](https://www.credly.com/badges/76a468b9-bfd8-4499-a45e-829921540479/linked_in_profile)

## Selected work

### [DevOps Release Kit](https://github.com/chrisjonessr127/mgcj-labs-devops-release-kit-preview) · AWS and CI/CD

A healthy endpoint can still be running yesterday’s build. I built a release workflow for a Docker application on ECS Fargate that pins images by digest, verifies the requested release and supports rollback to a previous task definition. Terraform defines the infrastructure and GitHub Actions uses short-lived AWS credentials through OIDC.

[Architecture diagram](https://github.com/chrisjonessr127/mgcj-labs-devops-release-kit-preview/blob/main/ARCHITECTURE.md) · [Python preflight check](https://github.com/chrisjonessr127/mgcj-labs-devops-release-kit-preview/blob/main/preflight.py)

### [Job Desk](https://github.com/chrisjonessr127/chrisjonessr127/blob/main/JobDesk.md) · Local AI and performance testing

I built a tool to prioritize job postings and tested two Ollama configurations on the same 24 listings. The candidate ranked two more pairs correctly, but median batch time rose from **18.3 to 39.1 seconds**. I kept the existing configuration.

[Reproduce the scores](https://github.com/chrisjonessr127/chrisjonessr127/blob/main/benchmark.py) · [Review the tests](https://github.com/chrisjonessr127/chrisjonessr127/blob/main/test_benchmark.py)

### MGCJ Security Desk · Security automation

I brought scanner results into PostgreSQL and grouped repeat observations using SHA-256 fingerprints. I used n8n for workflow automation and local Ollama for advisory triage. In my November 2026 lab snapshot, **255 observations yielded 216 distinct findings and 39 repeats**. All nine end-to-end checks passed. Each distinct finding still needs review.

### [DevOps Drills](https://mgcjlabs.com/devops-drills) · Incident response

I turned three troubleshooting scenarios into free, phone-friendly exercises. Investigate a Linux disk alert, an unreachable Docker container or a failed GitHub Actions run. For a terminal exercise, try the [Linux Health Lab](https://mgcjlabs.com/free-linux-health-lab) with a Python monitor and six tests.

### [Local document search](https://github.com/chrisjonessr127/medicaid-rag) · Python and PostgreSQL

I built a retrieval assistant using Ollama, pgvector and Streamlit. The demo generates fictional documents locally so you can inspect the ingestion and search flow with sample data.
