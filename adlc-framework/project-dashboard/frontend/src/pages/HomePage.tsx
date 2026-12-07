import React from 'react';
import { Link } from 'react-router-dom';
import {
  ArrowUpRight,
  CheckCircle2,
  Circle,
  Clock,
  GitBranch,
  RefreshCw,
  Sparkles,
  Users,
  Zap,
} from 'lucide-react';
import { useWorkspace } from '../context/WorkspaceContext';
import { formatTokens, SpecBadge } from '../components/ui/Badges';
import { GitHubIcon } from '../components/ui/GitHubIcon';

export const HomePage: React.FC = () => {
  const { snapshot, telemetryTotals, syncWorkspace } = useWorkspace();
  const { projects, tasks, members, updates, workspaceContext } = snapshot;

  const doneCount = tasks.filter((t) => t.status === 'done').length;
  const todoCount = tasks.filter((t) => t.status === 'backlog').length;
  const inProgressCount = tasks.filter((t) => t.status === 'in_progress').length;
  const reviewCount = tasks.filter((t) => t.status === 'review').length;
  const totalTasks = tasks.length || 1;
  const completionPct = Math.round((doneCount / totalTasks) * 100);
  const ringCircumference = 2 * Math.PI * 42;
  const ringOffset = ringCircumference * (1 - completionPct / 100);
  const taskStatusCards = [
    {
      key: 'todo',
      label: 'To Do',
      count: todoCount,
      pct: Math.round((todoCount / totalTasks) * 100),
      cardClass: 'glass-panel',
      badgeClass: 'bg-slate-500/15 text-slate-600 dark:text-slate-300',
      ringStroke: '#64748b',
      trackStroke: 'var(--glass-border)',
      subClass: 'text-[var(--text-secondary)]',
    },
    {
      key: 'in_progress',
      label: 'In-Progress',
      count: inProgressCount,
      pct: Math.round((inProgressCount / totalTasks) * 100),
      cardClass: 'glass-panel',
      badgeClass: 'bg-sky-500/15 text-sky-600 dark:text-sky-300',
      ringStroke: '#0ea5e9',
      trackStroke: 'var(--glass-border)',
      subClass: 'text-[var(--text-secondary)]',
    },
    {
      key: 'review',
      label: 'Review',
      count: reviewCount,
      pct: Math.round((reviewCount / totalTasks) * 100),
      cardClass: 'glass-panel',
      badgeClass: 'bg-amber-500/15 text-amber-600 dark:text-amber-300',
      ringStroke: '#f59e0b',
      trackStroke: 'var(--glass-border)',
      subClass: 'text-[var(--text-secondary)]',
    },
    {
      key: 'done',
      label: 'Complete',
      count: doneCount,
      pct: completionPct,
      cardClass: 'tandeo-dark-card',
      badgeClass: 'bg-white/10 text-[var(--accent)]',
      ringStroke: 'var(--accent)',
      trackStroke: 'rgba(255,255,255,0.15)',
      subClass: 'opacity-75',
    },
  ];

  const onlineMembers = members.filter((m) => m.status !== 'offline');
  const todayTasks = tasks.filter((t) => t.status !== 'done').slice(0, 5);
  const totalHoursWeek = tasks.reduce((s, t) => s + (t.estimatedHours ?? 0), 0);

  return (
    <div className="space-y-5">
      {/* Live ADLC Workspace Sync Banner */}
      {workspaceContext && (
        <div className="glass-panel px-4 py-3.5 sm:px-5 flex flex-wrap items-center justify-between gap-3 min-w-0">
          <div className="flex flex-wrap items-center gap-2.5 sm:gap-3 text-xs min-w-0 w-full xl:w-auto">
            <span className="px-2.5 py-1 rounded-full bg-emerald-500/15 text-emerald-600 dark:text-emerald-300 font-semibold max-w-full">
              Live Sync · {workspaceContext.frameworkLabel || 'ADLC'} v{workspaceContext.frameworkVersion}
            </span>
            {workspaceContext.projectTopic && (
              <span className="px-2.5 py-1 rounded-full bg-violet-500/15 text-violet-600 dark:text-violet-300 font-medium max-w-full break-words">
                {workspaceContext.projectTopic}
              </span>
            )}
            <span className="font-mono text-[var(--text-secondary)] truncate max-w-full sm:max-w-md min-w-0" title={workspaceContext.workspaceRoot}>
              {workspaceContext.workspaceRoot}
            </span>
            <span className="inline-flex items-center gap-1 font-mono text-[var(--text-primary)] max-w-full">
              <GitBranch className="w-3.5 h-3.5 shrink-0" />
              <span className="truncate">{workspaceContext.gitBranch}</span>
              {workspaceContext.gitDirtyCount > 0 && (
                <span className="text-amber-500 shrink-0">({workspaceContext.gitDirtyCount} modified)</span>
              )}
            </span>
            {workspaceContext.gitUserName && (
              <span className="text-[var(--text-secondary)] max-w-full break-all sm:break-normal" title={workspaceContext.gitUserEmail || ''}>
                {workspaceContext.gitUserName}
                {workspaceContext.gitUserEmail ? ` (${workspaceContext.gitUserEmail})` : ''}
              </span>
            )}
            {workspaceContext.gitRemoteOrigin && (
              <a
                href={workspaceContext.gitRemoteOrigin}
                target="_blank"
                rel="noreferrer"
                className="inline-flex items-center gap-1.5 text-[var(--accent-strong)] hover:underline font-mono shrink-0"
              >
                <GitHubIcon className="w-3.5 h-3.5" />
                <span>Origin</span>
                <ArrowUpRight className="w-3 h-3" />
              </a>
            )}
            <span className="text-[var(--text-muted)]">
              {workspaceContext.features.length} specs · {workspaceContext.commands.length} commands
            </span>
          </div>
          <button
            type="button"
            onClick={() => void syncWorkspace()}
            className="min-h-[44px] sm:min-h-[32px] px-3.5 py-1.5 rounded-full glass-panel-subtle text-xs font-semibold flex items-center gap-1.5 hover:border-[var(--glass-border-hover)] shrink-0"
          >
            <RefreshCw className="w-3.5 h-3.5" />
            Sync Workspace
          </button>
        </div>
      )}

      {/* Top Row: Day at a glance + Progress Ring + Next Meeting + Week Figures */}
      <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-4">
        {/* Progress Ring Card */}
        <Link
          to="/projects"
          className="glass-panel p-5 flex items-center justify-between gap-4 hover:border-[var(--glass-border-hover)] transition cursor-pointer"
        >
          <div>
            <div className="text-xs font-medium text-[var(--text-muted)]">Day at a glance</div>
            <div className="font-heading text-3xl font-bold mt-1 text-[var(--text-primary)]">
              {completionPct}%
            </div>
            <div className="text-xs text-[var(--text-secondary)] mt-1">
              {doneCount} of {tasks.length} tasks shipped
            </div>
          </div>
          <svg className="w-24 h-24 -rotate-90 shrink-0" viewBox="0 0 100 100">
            <circle
              cx="50"
              cy="50"
              r="42"
              fill="none"
              stroke="var(--glass-border)"
              strokeWidth="10"
            />
            <circle
              cx="50"
              cy="50"
              r="42"
              fill="none"
              stroke="var(--accent-strong)"
              strokeWidth="10"
              strokeLinecap="round"
              strokeDasharray={ringCircumference}
              strokeDashoffset={ringOffset}
              className="transition-all duration-500"
            />
          </svg>
        </Link>

        {/* Specs & Commands Readiness Card */}
        <Link
          to="/projects"
          className="tandeo-dark-card p-5 flex flex-col justify-between hover:opacity-95 transition cursor-pointer"
        >
          <div className="flex items-center justify-between">
            <span className="px-2 py-0.5 rounded-full text-[10px] font-semibold bg-white/10 text-[var(--accent)]">
              SPECS &amp; AGENTS
            </span>
            <span className="text-xs opacity-70 flex items-center gap-1">
              Board <ArrowUpRight className="w-3 h-3" />
            </span>
          </div>
          <div className="mt-3">
            <div className="font-heading font-semibold text-2xl">
              {workspaceContext?.features.length ?? 0} specs
            </div>
            <div className="text-xs opacity-70 mt-0.5">
              {workspaceContext?.commands.length ?? 0} *-ca-agent commands active
            </div>
          </div>
          <div className="mt-4 flex items-center justify-between">
            <div className="flex -space-x-2">
              {members.slice(0, 3).map((m) => (
                <div
                  key={m.id}
                  className="w-6 h-6 rounded-full border border-zinc-900 flex items-center justify-center text-[9px] font-bold text-zinc-900"
                  style={{ backgroundColor: m.accentColor }}
                >
                  {m.avatarInitials}
                </div>
              ))}
            </div>
            <span className="px-3 py-1 rounded-full lime-glow-btn text-[11px] font-semibold">
              Open
            </span>
          </div>
        </Link>

        {/* Figures for the Week */}
        <Link
          to="/projects"
          className="tandeo-warm-card p-5 flex flex-col justify-between hover:opacity-95 transition cursor-pointer"
        >
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold opacity-80">Figures for the week</span>
            <Clock className="w-4 h-4 opacity-70" />
          </div>
          <div className="my-2">
            <div className="font-heading text-3xl font-bold">{totalHoursWeek} h</div>
            <div className="text-xs opacity-75 mt-0.5">Scheduled across {projects.length} projects</div>
          </div>
          <div className="flex items-center justify-between text-xs font-medium pt-2 border-t border-black/10">
            <span>{tasks.filter((t) => t.status === 'in_progress').length} in progress</span>
            <span>{tasks.filter((t) => t.status === 'review').length} in review</span>
          </div>
        </Link>

        {/* Dual-Budget Token Telemetry Pulse */}
        <Link
          to="/analytics"
          className="glass-panel p-5 flex flex-col justify-between hover:border-[var(--glass-border-hover)] transition cursor-pointer"
        >
          <div className="flex items-center justify-between">
            <span className="text-xs font-medium text-[var(--text-muted)] flex items-center gap-1.5">
              <Zap className="w-3.5 h-3.5 text-[var(--accent-strong)]" />
              Dual-Budget Telemetry
            </span>
            <span className="text-xs font-mono font-semibold text-[var(--text-primary)]">
              ${telemetryTotals.totalCostUsd.toFixed(2)}
            </span>
          </div>
          <div className="my-2">
            <div className="font-heading text-2xl font-bold text-[var(--text-primary)]">
              {formatTokens(telemetryTotals.totalTokens)} tok
            </div>
            <div className="text-xs text-[var(--text-secondary)] mt-0.5">
              {telemetryTotals.budgetUsedPct}% of daily cap · {telemetryTotals.leanPct}% Lean-Burn
            </div>
          </div>
          <div className="h-2 rounded-full bg-black/10 dark:bg-white/10 overflow-hidden">
            <div
              className="h-full rounded-full transition-all"
              style={{ width: `${telemetryTotals.budgetUsedPct}%`, backgroundColor: 'var(--accent-strong)' }}
            />
          </div>
        </Link>
      </div>

      {/* Task Status KPI Row: To Do, In-Progress, Review, Complete */}
      <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-4">
        {taskStatusCards.map((card) => {
          const offset = ringCircumference * (1 - card.pct / 100);
          return (
            <Link
              key={card.key}
              to="/projects"
              className={`${card.cardClass} p-5 flex items-center justify-between gap-4 hover:opacity-95 hover:border-[var(--glass-border-hover)] transition cursor-pointer`}
            >
              <div>
                <span className={`inline-block px-2 py-0.5 rounded-full text-[10px] font-semibold uppercase tracking-wide ${card.badgeClass}`}>
                  Task · {card.label}
                </span>
                <div className="font-heading text-3xl font-bold mt-1">
                  {card.count}
                </div>
                <div className={`text-xs mt-1 ${card.subClass}`}>
                  {card.pct}% of {tasks.length} tracked tasks
                </div>
              </div>
              <svg className="w-24 h-24 -rotate-90 shrink-0" viewBox="0 0 100 100">
                <circle
                  cx="50"
                  cy="50"
                  r="42"
                  fill="none"
                  stroke={card.trackStroke}
                  strokeWidth="10"
                />
                <circle
                  cx="50"
                  cy="50"
                  r="42"
                  fill="none"
                  stroke={card.ringStroke}
                  strokeWidth="10"
                  strokeLinecap="round"
                  strokeDasharray={ringCircumference}
                  strokeDashoffset={offset}
                  className="transition-all duration-500"
                />
              </svg>
            </Link>
          );
        })}
      </div>

      {/* Main Grid: Project Progress + Today's Agenda + Who is Around */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-5">
        {/* Project Progress */}
        <div className="lg:col-span-5 glass-panel p-5 space-y-4">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="font-heading font-semibold text-base text-[var(--text-primary)]">
                Project progress
              </h2>
              <p className="text-xs text-[var(--text-muted)]">Active studio & repository tracks</p>
            </div>
            <Link to="/projects" className="text-xs font-medium text-[var(--text-secondary)] hover:underline">
              View board →
            </Link>
          </div>
          <div className="space-y-3.5">
            {projects.slice(0, 5).map((p) => (
              <Link key={p.id} to="/projects" className="block space-y-1.5 rounded-lg p-1.5 -m-1.5 hover:bg-black/5 dark:hover:bg-white/5 transition">
                <div className="flex items-center justify-between text-xs">
                  <div className="flex items-center gap-2 min-w-0">
                    <span
                      className="w-2.5 h-2.5 rounded-full shrink-0"
                      style={{ backgroundColor: p.color ?? 'var(--accent-strong)' }}
                    />
                    <span className="font-semibold text-[var(--text-primary)] truncate">{p.name}</span>
                    <span className="hidden sm:inline-flex items-center gap-1 text-[10px] font-mono text-[var(--text-muted)]">
                      <GitBranch className="w-2.5 h-2.5" />
                      {p.branch}
                    </span>
                  </div>
                  <div className="flex items-center gap-2 shrink-0">
                    <SpecBadge status={p.specStatus} />
                    <span className="font-mono font-semibold text-[var(--text-primary)]">{p.progress}%</span>
                  </div>
                </div>
                <div className="h-2 rounded-full bg-black/10 dark:bg-white/10 overflow-hidden">
                  <div
                    className="h-full rounded-full transition-all"
                    style={{ width: `${p.progress}%`, backgroundColor: p.color ?? 'var(--accent-strong)' }}
                  />
                </div>
              </Link>
            ))}
          </div>
        </div>

        {/* Today's Agenda */}
        <div className="lg:col-span-4 glass-panel p-5 space-y-4">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="font-heading font-semibold text-base text-[var(--text-primary)]">
                Today&apos;s agenda
              </h2>
              <p className="text-xs text-[var(--text-muted)]">Active workspace tasks</p>
            </div>
            <Link to="/projects" className="text-xs font-medium text-[var(--text-secondary)] hover:underline">
              All tasks →
            </Link>
          </div>
          <div className="space-y-2">
            {todayTasks.map((t) => {
              const proj = projects.find((p) => p.id === t.projectId);
              const assignee = members.find((m) => m.id === t.assigneeId);
              return (
                <Link
                  key={t.id}
                  to="/projects"
                  className="w-full flex items-center justify-between gap-3 p-2.5 rounded-xl glass-panel-subtle hover:border-[var(--glass-border-hover)] transition text-left"
                >
                  <div className="flex items-center gap-2.5 min-w-0">
                    {t.status === 'done' ? (
                      <CheckCircle2 className="w-4 h-4 text-[var(--accent-strong)] shrink-0" />
                    ) : (
                      <Circle className="w-4 h-4 text-[var(--text-muted)] shrink-0" />
                    )}
                    <div className="min-w-0">
                      <div className="text-xs font-semibold text-[var(--text-primary)] truncate">{t.title}</div>
                      <div className="text-[10px] text-[var(--text-muted)] truncate">
                        {proj?.name ?? 'Studio'} · {t.estimatedHours ?? 8}h
                      </div>
                    </div>
                  </div>
                  <div
                    className="w-6 h-6 rounded-full shrink-0 flex items-center justify-center text-[9px] font-bold text-zinc-900"
                    style={{ backgroundColor: assignee?.accentColor ?? '#a3e635' }}
                  >
                    {assignee?.avatarInitials ?? 'TM'}
                  </div>
                </Link>
              );
            })}
            {todayTasks.length === 0 && (
              <Link
                to="/projects"
                className="block p-3 rounded-xl glass-panel-subtle text-xs text-[var(--text-secondary)] hover:border-[var(--glass-border-hover)] transition"
              >
                All queued tasks are shipped. Open Board →
              </Link>
            )}
          </div>
        </div>

        {/* Who is Around + Recent Updates */}
        <div className="lg:col-span-3 space-y-4">
          <div className="glass-panel p-5 space-y-3">
            <div className="flex items-center justify-between">
              <h2 className="font-heading font-semibold text-base text-[var(--text-primary)] flex items-center gap-2">
                <Users className="w-4 h-4" />
                Who is around
              </h2>
              <Link to="/team" className="text-xs font-mono text-[var(--text-muted)] hover:underline">
                {onlineMembers.length} active →
              </Link>
            </div>
            <div className="space-y-2.5">
              {members.slice(0, 5).map((m) => (
                <Link key={m.id} to="/team" className="flex items-center justify-between gap-2 rounded-lg p-1 -m-1 hover:bg-black/5 dark:hover:bg-white/5 transition">
                  <div className="flex items-center gap-2.5 min-w-0">
                    <div className="relative">
                      <div
                        className="w-8 h-8 rounded-full flex items-center justify-center text-[10px] font-bold text-zinc-900"
                        style={{ backgroundColor: m.accentColor }}
                      >
                        {m.avatarInitials}
                      </div>
                      <span
                        className={`absolute bottom-0 right-0 w-2.5 h-2.5 rounded-full border-2 border-white dark:border-zinc-900 ${
                          m.status === 'online'
                            ? 'bg-emerald-500'
                            : m.status === 'focus'
                            ? 'bg-amber-400'
                            : 'bg-zinc-400'
                        }`}
                      />
                    </div>
                    <div className="min-w-0">
                      <div className="text-xs font-semibold text-[var(--text-primary)] truncate">{m.name}</div>
                      <div className="text-[10px] text-[var(--text-muted)] truncate">{m.role}</div>
                    </div>
                  </div>
                  {m.kind === 'agent' && (
                    <Sparkles className="w-3.5 h-3.5 text-[var(--accent-strong)] shrink-0" />
                  )}
                </Link>
              ))}
            </div>
          </div>

          <div className="glass-panel p-4 space-y-2">
            <div className="flex items-center justify-between">
              <div className="text-xs font-semibold text-[var(--text-primary)]">Latest studio updates</div>
              <Link to="/projects" className="text-[11px] text-[var(--text-muted)] hover:underline">
                All →
              </Link>
            </div>
            {updates.slice(0, 2).map((u) => {
              const isPushed = Boolean(
                u.commitRef && workspaceContext?.pushedCommits?.includes(u.commitRef)
              );
              const commitHref =
                isPushed && workspaceContext?.gitRemoteOrigin
                  ? `${workspaceContext.gitRemoteOrigin.replace(/\/+$/, '')}/commit/${u.commitRef}`
                  : null;
              return (
                <div key={u.id} className="p-2.5 rounded-xl glass-panel-subtle text-[11px] space-y-1 hover:border-[var(--glass-border-hover)] transition">
                  <Link to="/projects" className="block font-medium text-[var(--text-primary)] hover:underline">
                    {u.summary}
                  </Link>
                  <div className="flex items-center justify-between text-[10px] text-[var(--text-muted)] font-mono">
                    {commitHref ? (
                      <a
                        href={commitHref}
                        target="_blank"
                        rel="noreferrer"
                        className="inline-flex items-center gap-1 text-[var(--accent-strong)] hover:underline"
                      >
                        <GitHubIcon className="w-3 h-3" />
                        <span>{u.commitRef}</span>
                        <ArrowUpRight className="w-2.5 h-2.5" />
                      </a>
                    ) : (
                      <span className="inline-flex items-center gap-1">
                        {u.commitRef && <GitHubIcon className="w-3 h-3" />}
                        <span>{u.commitRef ?? u.updateType}</span>
                      </span>
                    )}
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      </div>
    </div>
  );
};