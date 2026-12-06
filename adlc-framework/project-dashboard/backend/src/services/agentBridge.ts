import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { writeLog } from './logger.js';

export type InboxStatus = 'PENDING' | 'IN_PROGRESS' | 'DONE';

export interface DashboardInboxItem {
  id: string;
  createdAt: string;
  kind: string;
  target: string;
  instruction: string;
  status: InboxStatus;
}

const INBOX_MARKER = '<!-- DASHBOARD-INBOX-ROWS -->';

const INBOX_TOP = `# Dashboard Agent Inbox

> **Document class:** Living feature/specification  
> **Framework:** Agentic-Development  
> **Guideline baseline:** 1.0.0  
> **Status:** Active; auto-synced with Project Dashboard

## Purpose

Queues dashboard-created feature requests, tasks, and updates for AI coding agents to develop.

## Agent read trigger

**MUST** read or consult this file: Before starting work or when running \`/implement-ca-agent\` or \`/task-ca-agent\`.

## Queue

| ID | Created At | Type | Target | Instruction | Status |
|---|---|---|---|---|---|
${INBOX_MARKER}
`;

const INBOX_BOTTOM = `
## Evidence and change control

- **MUST** record owner, revision/date, and traceable evidence when marking items \`DONE\`.

## Agentic-Development enforcement

- **MUST** verify the latest approved feature spec version before changing production implementation.
`;

function sanitizeCell(value: string): string {
  return value.replace(/\|/g, '/').replace(/\r?\n/g, ' ').trim();
}

export function readDashboardInbox(workspaceRoot: string): DashboardInboxItem[] {
  const inboxPath = path.join(workspaceRoot, 'docs', 'dashboard-inbox.md');
  if (!fs.existsSync(inboxPath)) return [];
  try {
    const raw = fs.readFileSync(inboxPath, 'utf8');
    const items: DashboardInboxItem[] = [];
    for (const line of raw.split(/\r?\n/)) {
      if (!line.startsWith('|')) continue;
      const cells = line
        .split('|')
        .slice(1, -1)
        .map((c) => c.trim());
      if (cells.length < 6 || !/^REQ-\d+/i.test(cells[0])) continue;
      const st = cells[5].toUpperCase();
      const status: InboxStatus = st === 'DONE' ? 'DONE' : st === 'IN_PROGRESS' ? 'IN_PROGRESS' : 'PENDING';
      items.push({
        id: cells[0],
        createdAt: cells[1],
        kind: cells[2],
        target: cells[3],
        instruction: cells[4],
        status,
      });
    }
    return items;
  } catch {
    return [];
  }
}

export function queueDashboardRequest(
  _workspaceRoot: string,
  _input: { kind: string; target: string; instruction: string; status?: InboxStatus }
): DashboardInboxItem | null {
  // One-way tracker mode: never write from project-dashboard back to universal project docs/
  return null;
}

export function updateInboxStatus(
  _workspaceRoot: string,
  _id: string,
  _status: InboxStatus
): DashboardInboxItem | null {
  // One-way tracker mode: never write from project-dashboard back to universal project docs/
  return null;
}

export function syncTaskToDocs(
  _workspaceRoot: string,
  _task: { id: string; title: string; status: string; priority: string }
): void {
  // One-way tracker mode: tasks are tracked in SQLite only; never mutate docs/task.md
}

export function dispatchToLocalAgentCli(_workspaceRoot: string, _instruction: string): boolean {
  // One-way tracker mode: never dispatch CLI writes into universal project workspace
  return false;
}
