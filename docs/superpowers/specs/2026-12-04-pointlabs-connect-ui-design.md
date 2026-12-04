# Pointlabs Connect UI and half-day leave refinement

## Objective

Refine the existing Pointlabs HR application into **Pointlabs Connect** without replacing its established green workspace identity or altering unrelated operational workflows. The result must improve clarity, alignment, typography and responsiveness across the login screen, dashboard, leave workflow and shared form patterns.

## Approved visual direction

The user selected the conservative refinement direction:

- Retain the current deep-green sidebar and light workspace canvas.
- Use warm gold as a focused accent for primary actions, active navigation, keyboard focus and small headings.
- Do not reproduce the AI-generated background artwork from the supplied references.
- Adopt the references' hierarchy: generous whitespace, strong dark headings, compact uppercase labels, clean white surfaces, restrained cards and clear action placement.
- Use **Pointlabs Connect** in all user-facing product names, including page titles, login, navigation branding, dashboard labels, PWA metadata and email wording where appropriate.
- Use a more elegant, legible sans-serif stack with reliable local fallbacks. Avoid a runtime dependency on a third-party font host.

## Leave request design

### Employee-facing controls

Replace the Leave duration, Half-Day Session and Deduct From controls with one Leave type field:

- Existing leave types retain their existing full-day behavior.
- Add two virtual choices at the end of the menu:
  - `AM Half Day`
  - `PM Half Day`
- Selecting either half-day option:
  - represents one work date;
  - stores `duration_type=half_day` and the corresponding existing `half_day_session` value;
  - uses the Annual Leave record as the request's `leave_type_id`;
  - calculates exactly `0.5` day;
  - hides/disables the end-date field and sends the start date as the end date;
  - has no employee-visible balance-source choice.

### Business rules

- Half-day requests may only deduct Annual Leave; Casual Leave is not selectable for this workflow.
- Existing full-day leave requests and historical records remain unchanged.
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

- Audit form grids and conditional controls across the system.
- Fields intended to appear together must share a row baseline, width and label cadence at desktop width.
- Conditional fields must collapse cleanly without blank visual space.
- On tablet and mobile, controls must stack in a logical reading order and maintain usable touch targets.
- Shared controls use the same label style, corner radius, focus treatment, button height and spacing.
- Date formatting and existing business permissions remain unchanged.

## Scope boundaries

- No data resets, migration changes, permission weakening or unrelated workflow redesign.
- No new external UI framework or large design dependency.
- Existing logo asset remains the brand source.
- Existing dashboard/leave tests are extended rather than replacing prior coverage.

## Verification

- Add regression tests for AM and PM half-day submissions and confirmation that the Annual Leave record receives the 0.5-day request.
- Ensure no Casual Leave deduction can be requested through the new UI or backend form parser.
- Exercise full-day leave regression behavior.
- Run targeted leave tests, full test suite, Python compilation, `git diff --check`, migration head verification and browser smoke checks for login, dashboard and leave layout.
