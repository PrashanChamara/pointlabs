# Pointlabs Connect Login Reference Design

## Scope

Redesign the authenticated application's login screen only. The existing green
in-application dashboard and operational screens are explicitly out of scope.
The change must not alter authentication, CSRF, password recovery, accessibility
or responsive behavior.

## Visual direction

Use the tracked client reference at
`docs/superpowers/references/pointlabs-connect-login-reference.png` as a
composition guide rather than copying its AI-generated artwork:

- A deep navy left brand panel with restrained gold highlights and arcs.
- A clean white right authentication panel with gold interaction accents.
- The existing Pointlabs brand assets, including the supplied `logo.png`, rather
  than reproducing the reference image's marks.
- An elegant system font stack that keeps current browser compatibility.
- WCAG AA contrast for normal text, button labels, validation/error states and
  visible keyboard focus. Gold is an accent, not a substitute for legible text
  on white or navy surfaces.

## Left panel information hierarchy

1. Pointlabs corporate mark at the upper-left.
2. Large product lockup: `Pointlabs Connect`.
3. Divider followed by `PEOPLE | PERFORMANCE | GROWTH`.
4. Headline: `Your People Platform for a Connected Workforce.`
5. Supporting copy describing the integrated HR and employee experience.
6. Five compact, non-interactive capability labels: People Management, Leave &
   Attendance, Performance & Goals, Learning & Development, and Employee
   Wellbeing. These describe the product only; they do not claim the features
   are already available in navigation.

## Right panel

- Keep the existing User ID or registered email and Password fields.
- Preserve CSRF input, server validation, browser autocomplete and error state.
- Retain the secure sign-in and reset-password actions.
- Use a small gold divider under `WELCOME BACK`, navy headings, white inputs,
  gold focus/button accents and a security line at the bottom.

## Layout and implementation boundaries

- Desktop (761px and above): a two-column card at a maximum width of roughly
  1,190px; the brand panel is about 54% wide and the form panel about 46%.
- Tablet/mobile (760px and below): place the compact navy product introduction
  before the form, retain the corporate mark, product name, eyebrow and
  headline, and keep the form as the next logical tab sequence.
- At 560px and below, hide the capability strip and non-essential decorative
  arcs. Keep controls at least 44px high with no horizontal overflow.
- All new selectors must be scoped to `.login-layout` and `.login-*`; do not
  use the shared `.auth-main` as a login-specific selector. They must not
  change password-recovery, dashboard, sidebar or application-shell
  colors/layout. Do not alter shared application design tokens to achieve this.

## Responsive behavior

- Preserve functional responsive usability while changing the visual layout as
  defined above.
- All controls remain full-width and keyboard accessible, with logical focus
  order and a visible focus state.

## Verification

- Update focused authentication/UI tests for expected Pointlabs Connect text.
- Run the full pytest suite, Python compile checks and `git diff --check`.
- Perform browser checks at 1440px, 760px and 390px widths: no horizontal
  overflow, readable text, visible focus, usable touch targets and the
  capability strip hidden at the compact breakpoint. If browser access is not
  available, note that limitation without changing application behavior.
