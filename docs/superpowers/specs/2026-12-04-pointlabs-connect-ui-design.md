# Pointlabs Connect UI and half-day leave refinement

## Objective

Refine the existing Pointlabs HR application into **Pointlabs Connect** without replacing its established green workspace identity or altering unrelated operational workflows. The result must improve clarity, alignment, typography and responsiveness across the login screen, dashboard, leave workflow and shared form patterns.

## Approved visual direction

The user selected the conservative refinement direction:

- Retain the current deep-green sidebar and light workspace canvas.
- Use warm gold as a focused accent for primary actions, active navigation, keyboard focus and small headings.
- Do not reproduce the AI-generated background artwork from the supplied references.
- Adopt the references' hierarchy: generous whitespace, strong dark headings, compact uppercase labels, clean white surfaces, restrained cards and clear action placement.
- Use **Pointlabs Connect** in all user-facing product names, including page titles, login, navigation branding, dashboard labels, PWA metadata, emails, notifications and generated-document labels.
- Use a more elegant, legible sans-serif stack with reliable local fallbacks. Avoid a runtime dependency on a third-party font host.

## Leave request design

### Employee-facing controls

Replace the Leave duration, Half-Day Session and Deduct From controls with one Leave type field:

- Existing leave types retain their existing full-day behavior.
- Add two virtual choices at the end of the menu:
  - `am_half_day`, displayed as `AM Half Day`
  - `pm_half_day`, displayed as `PM Half Day`
- Selecting either half-day option:
  - represents one work date;
  - stores `duration_type=half_day` and the corresponding existing `half_day_session` value;
  - uses the Annual Leave record as the request's `leave_type_id`;
  - calculates exactly `0.5` day;
  - hides/disables the end-date field and sends the start date as the end date;
  - has no employee-visible balance-source choice.

### Business rules

- Half-day requests may only deduct Annual Leave; Casual Leave is not selectable for this workflow.
- The server accepts only the two documented virtual values for new or edited half-day requests. It maps them to `duration_type=half_day`, respectively `half_day_session=morning` or `afternoon`, and derives `end_date=start_date` before validation and persistence.
- Annual Leave is resolved from exactly one active leave type matching code `ANNUAL`, with a fallback only for a unique active type named `Annual Leave` in legacy tenants. Missing or ambiguous configuration fails safely; no other leave type is chosen.
- The former `half_day_leave_type` input is ignored/rejected. Crafted create or edit submissions cannot use Casual Leave or another source for a half-day request.
- The create route and `/leave/<id>/edit` use the same simplified UI, parsing and validation path.
- Existing full-day leave requests and historical records remain unchanged. Historical Casual half-day records remain readable, reportable and auditable without data rewrites. When a submitted/returned legacy Casual half-day is opened for editing, the form shows a clear non-editable legacy notice and a blank required leave-type selection; it never preselects Casual Leave. The employee must deliberately choose a compliant Annual AM/PM half day or a full-day leave type before saving.
- Server-side validation remains authoritative: session is valid, start/end dates are identical for half days, annual balance is sufficient, and overlap rules remain enforced.
- Request history, approvals, exports, notifications and audit descriptions continue to show `Half Day - Morning` or `Half Day - Afternoon` and `0.5 day`.
- Existing data migration and leave-request model fields remain; this is a presentation and routing simplification, not a destructive schema redesign.

## Login and dashboard design

### Login

- Keep the current two-panel layout but establish a clearer brand hierarchy on the left.
- Use Pointlabs Connect wording, refined typography and a calmer sign-in card.
- Preserve accessibility: explicit input labels, focus states, error presentation and high contrast.

### Dashboard

- Preserve the existing route, metrics and permissions.
- Use Pointlabs Connect as the product/workspace label.
- Refine the welcome area, metric cards, panels, labels and empty states for clear alignment and consistent spacing.
- Keep all actions in aligned action groups; no decorative AI art or additional functionality is required.

## Global form and responsive quality bar

- Audit the login, dashboard, leave create/edit, HR request, employee profile, employee create/edit, attendance correction, approval and report filter form grids and conditional controls.
- Fields intended to appear together must share a row baseline, width and label cadence at desktop width.
- Conditional fields must collapse cleanly without blank visual space.
- On tablet and mobile, controls must stack in a logical reading order and maintain usable touch targets.
- Shared controls use the same label style, corner radius, focus treatment, button height and spacing.
- Date formatting and existing business permissions remain unchanged.
- Review those screens at 1440px desktop, 768px tablet and 390px mobile widths.

## Naming and PWA completion criteria

- Replace `Pointlabs One` and prior `Pointlabs People Connect` labels in application pages, browser titles, login, navigation/mobile identity, PWA manifest, emails, leave notifications and generated leave/PDF labels with `Pointlabs Connect`.
- Preserve historical user-entered content and audit records; this is presentation and operational copy only.
- Update the service-worker cache revision when assets or PWA metadata change so installed clients receive the revised branding and CSS.

## Scope boundaries

- No data resets, migration changes, permission weakening or unrelated workflow redesign.
- No new external UI framework or large design dependency.
- Existing logo asset remains the brand source.
- Existing dashboard/leave tests are extended rather than replacing prior coverage.

## Verification

- Add regression tests for AM and PM half-day submissions, server-derived same-day persistence when end date is omitted or tampered with, and confirmation that the resolved Annual Leave record receives the 0.5-day request.
- Ensure no Casual Leave deduction can be requested through the UI, create parser or edit parser, including forged submissions; full-day Casual Leave and every other full-day leave type remain unchanged.
- Test Annual Leave resolution for `ANNUAL`, a unique `Annual Leave` name with a custom non-empty code, missing Annual Leave configuration and ambiguous qualifying configuration; all unsafe cases must reject without selecting another leave type.
- Test unknown/crafted virtual half-day choices on both create and edit routes: reject them without creating or modifying a leave request.
- Preserve and correctly display pre-existing Casual half-day records without rewriting them.
- Assert the half-day session and quantity in history, approval detail/queue, exports, notifications, audit events and leave emails where the existing flow emits those outputs.
- Add rendering checks for the single leave-type select, absence of removed fields, keyboard accessibility and the reviewed desktop/tablet/mobile layouts.
- Assert Pointlabs Connect naming in the manifest and key user-facing template/email surfaces, and validate the service-worker cache revision changes with the asset update.
- Run targeted leave tests, full test suite, Python compilation, `git diff --check`, migration head verification and browser smoke checks for login, dashboard and leave layout.
