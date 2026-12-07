import React, { useEffect, useMemo, useState } from 'react';
import { NavLink, Outlet, useLocation } from 'react-router-dom';
import {
  BarChart3,
  Bell,
  CalendarDays,
  Clock,
  Cloud,
  FolderKanban,
  Home,
  Menu,
  MessageSquare,
  Moon,
  PanelLeftClose,
  PanelLeftOpen,
  PanelTopClose,
  PanelTopOpen,
  Search,
  Settings,
  Sun,
  Undo2,
  Users,
  X,
} from 'lucide-react';
import { useWorkspace } from '../../context/WorkspaceContext';
import { useAppearance } from '../../context/AppearanceContext';
import { CommandFinderModal } from '../modals/CommandFinderModal';
import { ProjectChatPanel } from '../chat/ProjectChatPanel';

const NAV_ITEMS = [
  { to: '/home', label: 'Home', icon: Home },
  { to: '/projects', label: 'Projects', icon: FolderKanban },
  { to: '/team', label: 'Team', icon: Users },
  { to: '/analytics', label: 'Analytics', icon: BarChart3 },
  { to: '/calendar', label: 'Calendar', icon: CalendarDays },
  { to: '/settings', label: 'Settings', icon: Settings },
];

const ROUTE_TITLES: Record<string, { title: string; subtitle: string }> = {
  '/home': { title: 'Home', subtitle: 'Your studio day at a glance & telemetry pulse' },
  '/projects': { title: 'Your Projects', subtitle: 'Every client project, its tasks and where they stand' },
  '/team': { title: 'Your Team', subtitle: 'Manage the people behind every project' },
  '/analytics': { title: 'Team Analytics', subtitle: 'Project-scoped productivity, activity velocity & token budgets' },
  '/calendar': { title: 'Your Calendar', subtitle: 'Meetings, deadlines and days off in one place' },
  '/settings': { title: 'Settings', subtitle: 'Appearance, DB adapter & token budgets' },
};

export const AppShell: React.FC = () => {
  const { pathname } = useLocation();
  const {
    snapshot,
    telemetryTotals,
    chatMessages,
    undoToast,
    dismissUndo,
    errorToast,
    dismissError,
  } = useWorkspace();
  const { appearance, toggleTheme } = useAppearance();

  const [mobileOpen, setMobileOpen] = useState(false);
  const [finderOpen, setFinderOpen] = useState(false);
  const [notifOpen, setNotifOpen] = useState(false);
  const [notifReadAt, setNotifReadAt] = useState<number>(0);
  const [chatVisible, setChatVisible] = useState<boolean>(() => {
    try {
      return localStorage.getItem('sdd-vibe-chat-visible') !== 'false';
    } catch {
      return true;
    }
  });
  const [chatExpanded, setChatExpanded] = useState(false);
  const [sidebarVisible, setSidebarVisible] = useState<boolean>(() => {
    try {
      return localStorage.getItem('sdd-vibe-sidebar-visible') !== 'false';
    } catch {
      return true;
    }
  });
  const [topbarVisible, setTopbarVisible] = useState<boolean>(() => {
    try {
      return localStorage.getItem('sdd-vibe-topbar-visible') !== 'false';
    } catch {
      return true;
    }
  });

  const toggleSidebarVisible = (next: boolean) => {
    setSidebarVisible(next);
    try {
      localStorage.setItem('sdd-vibe-sidebar-visible', String(next));
    } catch {
      // ignore storage errors
    }
  };

  const toggleTopbarVisible = (next: boolean) => {
    setTopbarVisible(next);
    try {
      localStorage.setItem('sdd-vibe-topbar-visible', String(next));
    } catch {
      // ignore storage errors
    }
  };

  const toggleChatVisible = (next: boolean) => {
    setChatVisible(next);
    if (!next) setChatExpanded(false);
    try {
      localStorage.setItem('sdd-vibe-chat-visible', String(next));
    } catch {
      // ignore storage errors
    }
  };
  const [now, setNow] = useState(() => new Date());

  useEffect(() => {
    const id = window.setInterval(() => {
      setNow(new Date());
    }, 1000);
    return () => window.clearInterval(id);
  }, []);

  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        setFinderOpen((v) => !v);
      } else if (e.key === 'Escape') {
        setFinderOpen(false);
        setNotifOpen(false);
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, []);

  const isAdlc = (snapshot.workspaceContext?.projectTopic || '').toLowerCase().includes('adlc');
  const teamLabel = isAdlc ? 'Agent Team' : 'Dev Team';
  const navItems = useMemo(
    () =>
      NAV_ITEMS.map((item) => (item.to === '/team' ? { ...item, label: teamLabel } : item)),
    [teamLabel]
  );
  const meta =
    pathname === '/team'
      ? { title: teamLabel, subtitle: 'Developer & AI agent roster' }
      : ROUTE_TITLES[pathname] ?? ROUTE_TITLES['/home'];
  const codebaseName = useMemo(() => {
    const parts = (snapshot.settings.workspaceRoot || '').replace(/\\/g, '/').split('/').filter(Boolean);
    return parts[parts.length - 1] || snapshot.workspaceContext?.frameworkLabel || 'Agentic-SDD-Vibe';
  }, [snapshot.settings.workspaceRoot, snapshot.workspaceContext?.frameworkLabel]);

  const codebaseInitials = useMemo(() => {
    const words = codebaseName.split(/[-_\s]+/).filter(Boolean);
    if (words.length >= 2) return (words[0][0] + words[1][0]).toUpperCase();
    return codebaseName.slice(0, 2).toUpperCase();
  }, [codebaseName]);

  useEffect(() => {
    document.title = `${codebaseName} — Workspace & Token Telemetry`;
  }, [codebaseName]);
  const onlineCount = useMemo(
    () => snapshot.members.filter((m) => m.status !== 'offline').length,
    [snapshot.members]
  );

  const notifications = useMemo(() => {
    const list: Array<{ id: string; title: string; meta: string; createdAtMs: number }> = [];
    const pendingInbox = (snapshot.workspaceContext?.inbox ?? []).filter((i) => i.status !== 'DONE');
    for (const item of pendingInbox.slice(0, 3)) {
      list.push({
        id: `inbox-${item.id}`,
        title: `${item.id}: ${item.instruction}`,
        meta: `Agent Inbox · ${item.status}`,
        createdAtMs: new Date(item.createdAt).getTime() || Date.now(),
      });
    }
    if (telemetryTotals.budgetUsedPct >= 80 && (snapshot.settings.notifications?.budgetAlerts ?? true)) {
      list.push({
        id: 'budget-alert',
        title: `Token budget at ${telemetryTotals.budgetUsedPct}% of daily cap`,
        meta: `${telemetryTotals.totalTokens.toLocaleString()} tokens used`,
        createdAtMs: Date.now(),
      });
    }
    for (const u of snapshot.updates.slice(0, 4)) {
      list.push({
        id: u.id,
        title: u.summary,
        meta: `${u.updateType} · ${u.commitRef ?? 'recent'}`,
        createdAtMs: new Date(u.createdAt).getTime() || 0,
      });
    }
    return list.slice(0, 6);
  }, [snapshot.workspaceContext?.inbox, snapshot.updates, snapshot.settings.notifications?.budgetAlerts, telemetryTotals]);

  const unreadCount = useMemo(
    () => notifications.filter((n) => n.createdAtMs > notifReadAt).length,
    [notifications, notifReadAt]
  );



  const formattedTime = now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  const formattedDate = now.toLocaleDateString([], { day: 'numeric', month: 'short', weekday: 'short' });

  return (
    <div className="min-h-screen flex lg:gap-4 lg:p-4 text-[var(--text-primary)]">
      {mobileOpen && (
        <div
          className="fixed inset-0 z-30 bg-black/50 lg:hidden"
          onClick={() => setMobileOpen(false)}
        />
      )}

      {/* Left Frosted Sidebar */}
      <aside
        className={`fixed lg:sticky top-0 lg:top-4 left-0 z-40 h-screen lg:h-[calc(100vh-2rem)] w-[264px] shrink-0 p-4 flex flex-col justify-between glass-panel !rounded-3xl transition-transform duration-200 ${
          mobileOpen ? 'translate-x-0' : '-translate-x-full'
        } ${sidebarVisible ? 'lg:translate-x-0 lg:flex' : 'lg:hidden'}`}
      >
        <div className="space-y-4 overflow-y-auto pr-0.5">
          {/* Dynamic Codebase Brand */}
          <div className="flex items-center justify-between px-2 pt-1">
            <div className="flex items-center gap-2.5 min-w-0">
              <div className="w-8 h-8 rounded-xl tandeo-pill-active flex items-center justify-center font-extrabold text-xs shrink-0 shadow-sm">
                {codebaseInitials}
              </div>
              <span
                className="font-heading font-bold text-sm tracking-tight text-[var(--text-primary)] truncate"
                title={codebaseName}
              >
                {codebaseName}
              </span>
            </div>
            <button
              type="button"
              onClick={() => toggleSidebarVisible(false)}
              title="Hide sidebar"
              aria-label="Hide sidebar"
              className="hidden lg:inline-flex p-1.5 rounded-lg text-[var(--text-muted)] hover:text-[var(--text-primary)] hover:bg-[var(--glass-bg-subtle)] transition"
            >
              <PanelLeftClose className="w-4 h-4" />
            </button>
            <button
              type="button"
              onClick={() => setMobileOpen(false)}
              className="lg:hidden p-1 rounded-lg text-[var(--text-muted)] hover:text-[var(--text-primary)]"
            >
              <X className="w-4 h-4" />
            </button>
          </div>

          {/* Nav Links */}
          <nav className="space-y-1">
            {navItems.map(({ to, label, icon: Icon }) => (
              <NavLink
                key={to}
                to={to}
                onClick={() => setMobileOpen(false)}
                className={({ isActive }) =>
                  `flex items-center gap-3 px-3.5 py-2.5 rounded-full text-sm font-medium transition ${
                    isActive
                      ? 'tandeo-pill-active shadow-sm'
                      : 'text-[var(--text-secondary)] hover:text-[var(--text-primary)] hover:bg-[var(--glass-bg-subtle)]'
                  }`
                }
              >
                <Icon className="w-4 h-4" />
                <span>{label}</span>
              </NavLink>
            ))}
          </nav>

          {/* Embedded Project Chat Widget (Hideable & Expandable) */}
          <ProjectChatPanel
            visible={chatVisible}
            onHide={() => toggleChatVisible(false)}
            expanded={chatExpanded}
            onToggleExpand={() => setChatExpanded((v) => !v)}
            onlineCount={onlineCount}
          />
        </div>
      </aside>

      {/* Main Content Area */}
      <div className="flex-1 flex flex-col min-w-0">
        {/* Floating Restore Controls when Topbar is Hidden */}
        {!topbarVisible && !sidebarVisible && (
          <div className="fixed top-4 left-4 z-30">
            <button
              type="button"
              onClick={() => toggleSidebarVisible(true)}
              title="Show sidebar"
              aria-label="Show sidebar"
              className="hidden lg:inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full glass-panel text-xs font-semibold text-[var(--text-primary)] hover:border-[var(--glass-border-hover)] shadow-sm transition"
            >
              <PanelLeftOpen className="w-3.5 h-3.5" />
              Show Sidebar
            </button>
          </div>
        )}
        {!topbarVisible && (
          <div className="fixed top-4 right-4 z-30 flex items-center gap-2">
            <button
              type="button"
              onClick={() => toggleTopbarVisible(true)}
              title="Show top bar"
              aria-label="Show top bar"
              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full glass-panel text-xs font-semibold text-[var(--text-primary)] hover:border-[var(--glass-border-hover)] shadow-sm transition"
            >
              <PanelTopOpen className="w-3.5 h-3.5" />
              Show Topbar
            </button>
          </div>
        )}

        {/* Topbar */}
        {topbarVisible && (
        <header className="sticky top-0 z-20 px-4 lg:px-6 pt-3 pb-3 flex items-center justify-between gap-4 backdrop-blur-md">
          <div className="flex items-center gap-3 min-w-0">
            {!sidebarVisible && (
              <button
                type="button"
                onClick={() => toggleSidebarVisible(true)}
                title="Show sidebar"
                aria-label="Show sidebar"
                className="hidden lg:inline-flex p-2 rounded-xl glass-panel-subtle text-[var(--text-secondary)] hover:text-[var(--text-primary)] transition"
              >
                <PanelLeftOpen className="w-4 h-4" />
              </button>
            )}
            <button
              type="button"
              onClick={() => setMobileOpen(true)}
              className="lg:hidden p-2 rounded-xl glass-panel-subtle text-[var(--text-secondary)]"
            >
              <Menu className="w-5 h-5" />
            </button>
            <div className="min-w-0">
              <h1 className="font-heading text-2xl lg:text-[26px] font-semibold tracking-[-0.025em] text-[var(--text-primary)] truncate">
                {meta.title}
              </h1>
              <p className="text-[13px] text-[var(--text-muted)] mt-0.5 truncate">{meta.subtitle}</p>
            </div>
          </div>

          <div className="flex items-center gap-2 shrink-0">
            {/* Project Chat Toggle Pill */}
            <button
              type="button"
              onClick={() => {
                if (!chatVisible || !sidebarVisible) {
                  toggleChatVisible(true);
                  if (!sidebarVisible) toggleSidebarVisible(true);
                } else {
                  toggleChatVisible(false);
                }
              }}
              className={`flex items-center gap-1.5 px-3 py-1.5 rounded-full text-xs font-medium transition ${
                chatVisible && sidebarVisible
                  ? 'tandeo-pill-active shadow-sm'
                  : 'glass-panel !rounded-full text-[var(--text-primary)] hover:border-[var(--glass-border-hover)]'
              }`}
              title={chatVisible && sidebarVisible ? 'Hide Project Chat' : 'Open Project Chat'}
            >
              <MessageSquare className="w-3.5 h-3.5" />
              <span className="hidden sm:inline">Project Chat</span>
              {chatMessages.length > 0 && (
                <span className="px-1.5 py-0.2 rounded-full text-[9px] font-bold tandeo-warm-card">
                  {chatMessages.length}
                </span>
              )}
            </button>
            {/* Cmd+K Search Pill */}
            <button
              type="button"
              onClick={() => setFinderOpen(true)}
              className="hidden sm:flex items-center gap-2 px-3 py-1.5 rounded-full glass-panel !rounded-full text-xs text-[var(--text-secondary)] hover:border-[var(--glass-border-hover)] transition"
            >
              <Search className="w-3.5 h-3.5" />
              <span className="hidden md:inline">Search</span>
              <kbd className="text-[10px] font-mono px-1.5 py-0.5 rounded bg-black/5 dark:bg-white/10">⌘K</kbd>
            </button>

            {/* Notifications Bell */}
            <div className="relative">
              <button
                type="button"
                onClick={() => setNotifOpen((v) => !v)}
                className="relative w-9 h-9 rounded-full glass-panel !rounded-full flex items-center justify-center text-[var(--text-secondary)] hover:text-[var(--text-primary)]"
              >
                <Bell className="w-4 h-4" />
                {unreadCount > 0 && (
                  <span className="absolute -top-0.5 -right-0.5 w-4 h-4 rounded-full tandeo-warm-card text-[9px] font-bold flex items-center justify-center">
                    {unreadCount}
                  </span>
                )}
              </button>
              {notifOpen && (
                <div className="absolute right-0 mt-2 w-72 glass-panel p-3 space-y-2 z-50">
                  <div className="flex items-center justify-between">
                    <span className="text-xs font-semibold text-[var(--text-primary)]">Notifications</span>
                    {unreadCount > 0 && (
                      <button
                        type="button"
                        onClick={() => setNotifReadAt(Date.now())}
                        className="text-[10px] text-[var(--text-muted)] hover:text-[var(--text-primary)] underline"
                      >
                        Mark all read
                      </button>
                    )}
                  </div>
                  {notifications.length === 0 ? (
                    <div className="py-3 text-center text-[11px] text-[var(--text-muted)]">All caught up.</div>
                  ) : (
                    notifications.map((n) => (
                      <div key={n.id} className="p-2 rounded-xl glass-panel-subtle text-[11px] space-y-0.5">
                        <div className="font-medium text-[var(--text-primary)] line-clamp-2">{n.title}</div>
                        <div className="text-[10px] text-[var(--text-muted)]">{n.meta}</div>
                      </div>
                    ))
                  )}
                </div>
              )}
            </div>

            {/* Live Clock Pill */}
            <div className="hidden xl:flex items-center gap-2 px-3 py-1.5 rounded-full glass-panel !rounded-full text-xs">
              <Clock className="w-3.5 h-3.5 text-[var(--text-muted)]" />
              <div className="leading-tight">
                <div className="font-semibold text-[11px] text-[var(--text-primary)]">{formattedTime}</div>
                <div className="text-[9px] text-[var(--text-muted)]">{formattedDate}</div>
              </div>
            </div>

            {/* Workspace DB & Git Status Pill */}
            <div className="hidden xl:flex items-center gap-2 px-3 py-1.5 rounded-full glass-panel !rounded-full text-xs">
              <Cloud className="w-3.5 h-3.5 text-[var(--accent-strong)]" />
              <div className="leading-tight">
                <div className="font-semibold text-[11px] text-[var(--text-primary)] uppercase">
                  {snapshot.settings.dbProvider}
                </div>
                <div className="text-[9px] text-[var(--text-muted)]">
                  {snapshot.workspaceContext?.gitDirtyCount
                    ? `${snapshot.workspaceContext.gitDirtyCount} modified`
                    : 'Git clean'}
                </div>
              </div>
            </div>

            {/* Light / Dark Theme Switch */}
            <button
              type="button"
              onClick={toggleTheme}
              aria-label="Toggle theme"
              className="flex items-center gap-1 p-1 rounded-full glass-panel !rounded-full"
            >
              <span
                className={`w-6 h-6 rounded-full flex items-center justify-center transition ${
                  appearance.theme === 'dark' ? 'tandeo-pill-active' : 'text-[var(--text-muted)]'
                }`}
              >
                <Moon className="w-3 h-3" />
              </span>
              <span
                className={`w-6 h-6 rounded-full flex items-center justify-center transition ${
                  appearance.theme === 'light' ? 'tandeo-pill-active' : 'text-[var(--text-muted)]'
                }`}
              >
                <Sun className="w-3 h-3" />
              </span>
            </button>

            {/* Next Meeting Countdown Pill */}
            <button
              type="button"
              onClick={() => toggleTopbarVisible(false)}
              title="Hide top bar"
              aria-label="Hide top bar"
              className="p-2 rounded-full glass-panel-subtle text-[var(--text-secondary)] hover:text-[var(--text-primary)] transition"
            >
              <PanelTopClose className="w-4 h-4" />
            </button>
          </div>
        </header>
        )}

        {/* Page Outlet */}
        <main
          className={`flex-1 px-4 lg:px-6 pb-10 ${topbarVisible ? 'pt-2' : 'pt-14'} ${
            appearance.density === 'compact' ? 'space-y-4' : 'space-y-6'
          }`}
        >
          <Outlet />
        </main>
      </div>

      {/* Floating Error Toast */}
      {errorToast && (
        <div className="fixed bottom-16 left-1/2 -translate-x-1/2 z-50 flex items-center gap-3 px-4 py-2.5 rounded-full bg-rose-600 text-white shadow-2xl">
          <span className="text-xs font-medium">{errorToast}</span>
          <button
            type="button"
            onClick={dismissError}
            className="text-xs opacity-80 hover:opacity-100"
            aria-label="Dismiss error"
          >
            <X className="w-3.5 h-3.5" />
          </button>
        </div>
      )}

      {/* Floating Undo Toast */}
      {undoToast && (
        <div className="fixed bottom-5 left-1/2 -translate-x-1/2 z-50 flex items-center gap-3 px-4 py-2.5 rounded-full tandeo-dark-card shadow-2xl">
          <span className="text-xs font-medium">{undoToast.message}</span>
          <button
            type="button"
            onClick={undoToast.onUndo}
            className="px-3 py-1 rounded-full tandeo-warm-card text-xs font-semibold flex items-center gap-1"
          >
            <Undo2 className="w-3 h-3" />
            Undo
          </button>
          <button
            type="button"
            onClick={dismissUndo}
            className="text-xs opacity-60 hover:opacity-100"
          >
            <X className="w-3.5 h-3.5" />
          </button>
        </div>
      )}

      <CommandFinderModal open={finderOpen} onClose={() => setFinderOpen(false)} />
    </div>
  );
};