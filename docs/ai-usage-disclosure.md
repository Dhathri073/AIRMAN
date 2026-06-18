# AI Usage Disclosure

AI assisted in scaffolding code, project structure, and initial implementations. Generated code was manually reviewed and adjusted to ensure aviation-specific business rules and RBAC were enforced server-side.

- Used AI to generate: project scaffolding, model definitions, service skeletons, route scaffolding, and frontend placeholder components.
- Manually reviewed/changed: service logic for sortie state transitions, aircraft grounding, training approval rules, and audit logging; tests and seed data.
- Rejected AI suggestion: an initial naive state transition allowed direct SCHEDULED→AIRBORNE; I removed this and enforced the correct sequence.
- Personally designed: the audit service, RBAC dependency model, and test cases that validate aircraft grounding and training approval flows.
- Least confident about: frontend UX polish and Tailwind integration — these are functional stubs.

## Line-by-line walkthrough — backend function `release_sortie` (app/services/sortie_service.py)

1. `def release_sortie(session: Session, sortie_id: int, actor):` — function signature. Accepts a DB `session`, `sortie_id` to act on, and an `actor` object representing the calling user.
2. `sortie = session.get(Sortie, sortie_id)` — load the sortie; if not found, raise 404.
3. `if sortie.status != SortieStatus.SCHEDULED:` — enforce allowed precondition: only SCHEDULED can be released.
4. `if actor.role not in ALLOWED_RELEASE_ROLES:` — RBAC guard; only DISPATCHER/ADMIN can release.
5. `aircraft = session.get(Aircraft, sortie.aircraft_id)` — fetch assigned aircraft; required to check readiness.
6. `if aircraft.status != AircraftStatus.READY:` — business rule: aircraft must be READY.
7. `old = sortie.status; sortie.status = SortieStatus.RELEASED` — perform state transition and capture old value.
8. `session.add(sortie); session.commit(); session.refresh(sortie)` — persist change and refresh object.
9. `log_audit(session, getattr(actor,'id',None) or 0, "release_sortie", "sortie", sortie.id, old_value=str(old), new_value=str(sortie.status))` — write an audit entry for traceability.
10. `return sortie` — return updated sortie model to the caller.

Notes: the function centralizes validation (state+RBAC+aircraft readiness) and always writes an audit log after mutating state.

## Line-by-line walkthrough — frontend component `ToastProvider` (src/components/ToastProvider.tsx)

1. `const ToastContext = createContext<{push:(m:string)=>void}|undefined>(undefined)` — creates a React context typed to expose a `push` method.
2. `export function useToast(){ ... }` — custom hook that consumers use to get the `push` function; it throws if used outside the provider.
3. `const [toasts, setToasts] = useState<string[]>([])` — local state holds queued toast messages.
4. `function push(m:string){ setToasts(t=>[m,...t]); setTimeout(()=>setToasts(t=>t.slice(0,-1)),3000) }` — `push` prepends a new message and schedules its removal after 3s.
5. Provider renders children and a fixed-position list of toast elements at top-right. Each toast is a simple styled div.

This component is intentionally minimal and easy to replace with a production toaster (e.g., `react-hot-toast`).

