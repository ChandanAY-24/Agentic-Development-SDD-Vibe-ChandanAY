import React, { useEffect, useState } from 'react';
import { X } from 'lucide-react';
import { useWorkspace } from '../../context/WorkspaceContext';
import { Priority, TaskStatus, TokenTier } from '../../types';
import { GlassDatePicker } from '../ui/GlassDateTimePicker';

export type QuickActionMode = 'task' | 'update' | 'token';

interface QuickActionModalProps {
  open: boolean;
  initialMode?: QuickActionMode;
  defaultProjectId?: string;
  onClose: () => void;
}

export const QuickActionModal: React.FC<QuickActionModalProps> = ({
  open,
  initialMode = 'task',
  defaultProjectId,
  onClose,
}) => {
  const {
    snapshot,
    addProjectUpdate,
    logTokenEvent,
    createTask,
  } = useWorkspace();
  const { projects, members, settings } = snapshot;

  const [mode, setMode] = useState<QuickActionMode>(initialMode);

  useEffect(() => {
    if (open) setMode(initialMode);
  }, [open, initialMode]);

  // Task form
  const [taskTitle, setTaskTitle] = useState('');
  const [taskProjectId, setTaskProjectId] = useState(defaultProjectId ?? projects[0]?.id ?? 'proj-1');
  const [taskAssigneeId, setTaskAssigneeId] = useState(members[0]?.id ?? 'mem-1');
  const [taskStatus, setTaskStatus] = useState<TaskStatus>('backlog');
  const [taskPriority, setTaskPriority] = useState<Priority>('medium');
  const [taskDue, setTaskDue] = useState(() => new Date().toISOString().slice(0, 10));
  const [taskHours, setTaskHours] = useState(8);

  // Update form
  const [updProjectId, setUpdProjectId] = useState(projects[0]?.id ?? 'proj-1');
  const [updType, setUpdType] = useState<'commit' | 'spec' | 'milestone' | 'release'>('commit');
  const [updSummary, setUpdSummary] = useState('');
  const [updRef, setUpdRef] = useState('');

  // Token event form
  const [tokProjectId, setTokProjectId] = useState(projects[0]?.id ?? 'proj-1');
  const [tokModel, setTokModel] = useState(settings.modelPricing[0]?.model ?? 'gemini-2.5-flash-lite');
  const [tokTier, setTokTier] = useState<TokenTier>('lean');
  const [tokCommand, setTokCommand] = useState('/implement-ca-agent');
  const [tokInput, setTokInput] = useState(12000);
  const [tokOutput, setTokOutput] = useState(2400);
  const [tokCached, setTokCached] = useState(6000);

  useEffect(() => {
    if (defaultProjectId) {
      setTaskProjectId(defaultProjectId);
    }
  }, [defaultProjectId]);

  if (!open) return null;

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (mode === 'task' && taskTitle.trim()) {
      await createTask({
        projectId: taskProjectId,
        assigneeId: taskAssigneeId,
        title: taskTitle.trim(),
        status: taskStatus,
        priority: taskPriority,
        dueDate: taskDue,
        estimatedTokens: Number(taskHours) * 2000,
        tier: 'standard',
        estimatedHours: Number(taskHours),
      });
      setTaskTitle('');
      onClose();
    } else if (mode === 'update' && updSummary.trim()) {
      await addProjectUpdate(updProjectId, {
        authorId: members[0]?.id ?? 'mem-1',
        updateType: updType,
        summary: updSummary.trim(),
        commitRef: updRef.trim() || undefined,
      });
      setUpdSummary('');
      setUpdRef('');
      onClose();
    } else if (mode === 'token') {
      await logTokenEvent({
        projectId: tokProjectId,
        memberId: members[0]?.id ?? 'mem-1',
        model: tokModel,
        tier: tokTier,
        command: tokCommand,
        inputTokens: Number(tokInput),
        outputTokens: Number(tokOutput),
        cachedTokens: Number(tokCached),
      });
      onClose();
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-black/50 backdrop-blur-sm p-4"
      onClick={onClose}
    >
      <div
        className="glass-panel w-full max-w-lg p-6 space-y-5 shadow-2xl"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center justify-between gap-2">
          <div className="flex flex-wrap gap-1.5">
            {(['task', 'update', 'token'] as const).map((tab) => (
              <button
                key={tab}
                type="button"
                onClick={() => setMode(tab)}
                className={`px-3 py-1.5 rounded-full text-xs font-semibold capitalize transition ${
                  mode === tab
                    ? 'tandeo-pill-active'
                    : 'glass-panel-subtle text-[var(--text-secondary)] hover:text-[var(--text-primary)]'
                }`}
              >
                {tab}
              </button>
            ))}
          </div>
          <button
            type="button"
            onClick={onClose}
            className="p-1.5 rounded-full glass-panel-subtle text-[var(--text-muted)] hover:text-[var(--text-primary)]"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        <form onSubmit={handleSubmit} className="space-y-4">
          {mode === 'task' && (
            <>
              <input
                required
                autoFocus
                value={taskTitle}
                onChange={(e) => setTaskTitle(e.target.value)}
                placeholder="Task title (e.g. Card freeze modal)"
                className="w-full px-3.5 py-2.5 rounded-xl glass-panel-subtle text-sm outline-none"
              />
              <div className="grid grid-cols-2 gap-3">
                <select
                  value={taskProjectId}
                  onChange={(e) => setTaskProjectId(e.target.value)}
                  className="px-3 py-2 rounded-xl glass-panel-subtle text-xs outline-none"
                >
                  {projects.map((p) => (
                    <option key={p.id} value={p.id}>{p.name}</option>
                  ))}
                </select>
                <select
                  value={taskAssigneeId}
                  onChange={(e) => setTaskAssigneeId(e.target.value)}
                  className="px-3 py-2 rounded-xl glass-panel-subtle text-xs outline-none"
                >
                  {members.map((m) => (
                    <option key={m.id} value={m.id}>{m.name}</option>
                  ))}
                </select>
                <select
                  value={taskStatus}
                  onChange={(e) => setTaskStatus(e.target.value as TaskStatus)}
                  className="px-3 py-2 rounded-xl glass-panel-subtle text-xs outline-none"
                >
                  <option value="backlog">To do</option>
                  <option value="in_progress">In progress</option>
                  <option value="review">In review</option>
                  <option value="done">Done</option>
                </select>
                <select
                  value={taskPriority}
                  onChange={(e) => setTaskPriority(e.target.value as Priority)}
                  className="px-3 py-2 rounded-xl glass-panel-subtle text-xs outline-none"
                >
                  <option value="low">Low</option>
                  <option value="medium">Medium</option>
                  <option value="high">High</option>
                  <option value="critical">Critical</option>
                </select>
                <GlassDatePicker value={taskDue} onChange={setTaskDue} align="left" />
                <input
                  type="number"
                  min={1}
                  value={taskHours}
                  onChange={(e) => setTaskHours(Number(e.target.value))}
                  placeholder="Est. hours"
                  className="px-3 py-2 rounded-xl glass-panel-subtle text-xs outline-none"
                />
              </div>
            </>
          )}

          {mode === 'update' && (
            <>
              <div className="grid grid-cols-2 gap-3">
                <select
                  value={updProjectId}
                  onChange={(e) => setUpdProjectId(e.target.value)}
                  className="px-3 py-2 rounded-xl glass-panel-subtle text-xs outline-none"
                >
                  {projects.map((p) => (
                    <option key={p.id} value={p.id}>{p.name}</option>
                  ))}
                </select>
                <select
                  value={updType}
                  onChange={(e) => setUpdType(e.target.value as 'commit' | 'spec' | 'milestone' | 'release')}
                  className="px-3 py-2 rounded-xl glass-panel-subtle text-xs outline-none"
                >
                  <option value="commit">Commit</option>
                  <option value="spec">Spec Transition</option>
                  <option value="milestone">Milestone</option>
                  <option value="release">Release</option>
                </select>
              </div>
              <textarea
                required
                rows={2}
                value={updSummary}
                onChange={(e) => setUpdSummary(e.target.value)}
                placeholder="Update summary..."
                className="w-full px-3.5 py-2.5 rounded-xl glass-panel-subtle text-xs outline-none"
              />
              <input
                value={updRef}
                onChange={(e) => setUpdRef(e.target.value)}
                placeholder="Commit hash or tag (optional)"
                className="w-full px-3.5 py-2 rounded-xl glass-panel-subtle text-xs font-mono outline-none"
              />
            </>
          )}

          {mode === 'token' && (
            <>
              <div className="grid grid-cols-2 gap-3">
                <select
                  value={tokProjectId}
                  onChange={(e) => setTokProjectId(e.target.value)}
                  className="px-3 py-2 rounded-xl glass-panel-subtle text-xs outline-none"
                >
                  {projects.map((p) => (
                    <option key={p.id} value={p.id}>{p.name}</option>
                  ))}
                </select>
                <select
                  value={tokTier}
                  onChange={(e) => setTokTier(e.target.value as TokenTier)}
                  className="px-3 py-2 rounded-xl glass-panel-subtle text-xs outline-none"
                >
                  <option value="lean">Lean-Burn</option>
                  <option value="standard">Standard</option>
                  <option value="full">Full-Potential</option>
                </select>
              </div>
              <div className="grid grid-cols-2 gap-3">
                <select
                  value={tokModel}
                  onChange={(e) => setTokModel(e.target.value)}
                  className="px-3 py-2 rounded-xl glass-panel-subtle text-xs outline-none"
                >
                  {settings.modelPricing.map((m) => (
                    <option key={m.model} value={m.model}>{m.model}</option>
                  ))}
                </select>
                <input
                  value={tokCommand}
                  onChange={(e) => setTokCommand(e.target.value)}
                  placeholder="/implement-ca-agent"
                  className="px-3 py-2 rounded-xl glass-panel-subtle text-xs font-mono outline-none"
                />
              </div>
              <div className="grid grid-cols-3 gap-2">
                <input
                  type="number"
                  value={tokInput}
                  onChange={(e) => setTokInput(Number(e.target.value))}
                  placeholder="Input"
                  className="px-3 py-2 rounded-xl glass-panel-subtle text-xs font-mono outline-none"
                />
                <input
                  type="number"
                  value={tokOutput}
                  onChange={(e) => setTokOutput(Number(e.target.value))}
                  placeholder="Output"
                  className="px-3 py-2 rounded-xl glass-panel-subtle text-xs font-mono outline-none"
                />
                <input
                  type="number"
                  value={tokCached}
                  onChange={(e) => setTokCached(Number(e.target.value))}
                  placeholder="Cached"
                  className="px-3 py-2 rounded-xl glass-panel-subtle text-xs font-mono outline-none"
                />
              </div>
            </>
          )}

          <div className="flex justify-end gap-2 pt-2">
            <button
              type="button"
              onClick={onClose}
              className="px-4 py-2 rounded-full glass-panel-subtle text-xs font-semibold"
            >
              Cancel
            </button>
            <button
              type="submit"
              className="px-5 py-2 rounded-full lime-glow-btn text-xs font-semibold disabled:opacity-40"
            >
              Save {mode}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};