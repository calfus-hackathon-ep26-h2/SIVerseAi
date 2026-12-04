# SIVerseAi

An AI-powered app that automates ERP (Enterprise Resource Planning) workflows to solve common business problems.

## Problem

Many teams still run day-to-day ERP work by hand: they key in data, reconcile records across modules, chase approvals and build reports. This work is slow and error-prone, and it takes people away from higher-value tasks.

## What we're building

SIVerseAi sits alongside an existing ERP system and automates repetitive business processes, such as:

- **Data entry and extraction**: pull data from invoices, purchase orders and emails, then create or update ERP records automatically.
- **Reconciliation**: match transactions across finance, inventory and procurement, and flag any mismatches.
- **Approval workflows**: route requests to the right approvers, send reminders and track their status.
- **Reporting and insights**: produce summaries and answer questions about ERP data in plain language.
- **Alerts**: catch anomalies early, such as low stock, overdue payments or unusual spending.

## Goals

- Cut manual effort and turnaround time on routine ERP tasks
- Improve data accuracy and consistency
- Give business users a simple, conversational way to work with ERP data

## Getting started

Built on the Aetherion SDK. Requires Python 3.12 and [uv](https://docs.astral.sh/uv/).

```bash
cp .env.example .env      # fill in values
uv sync
set -a && source .env && set +a
aetherion run
```

### Project layout

```
src/
  agent/     agent workflow (deterministic, no I/O) + metadata.json (UI triggers)
  tools/     tools: all external I/O (LLM, ERP APIs, storage) goes here
  prompts/   system prompt (to be added once the problem statement is final)
```

## Team

Built for the Calfus Hackathon (EP26-H2).
