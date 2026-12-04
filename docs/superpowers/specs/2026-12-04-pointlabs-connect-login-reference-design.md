# Pointlabs Connect Login Reference Design

## Scope

Redesign the authenticated application's login screen only. The existing green
in-application dashboard and operational screens are explicitly out of scope.
The change must not alter authentication, CSRF, password recovery, accessibility
or responsive behavior.

## Visual direction

Use the supplied client reference as a composition guide rather than copying its
AI-generated artwork:

- A deep navy left brand panel with restrained gold highlights and arcs.
- A clean white right authentication panel with gold interaction accents.
- The existing Pointlabs brand assets, including the supplied `logo.png`, rather
  than reproducing the reference image's marks.
- An elegant system font stack that keeps current browser compatibility.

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

## Responsive behavior

- Desktop remains a balanced two-column card.
- At tablet/mobile widths, show a compact navy product introduction above the
  login form; hide the decorative capability strip before it crowds the form.
- All controls remain full-width and keyboard accessible.

## Verification

- Update focused authentication/UI tests for expected Pointlabs Connect text.
- Run the full pytest suite, Python compile checks and `git diff --check`.
- Perform a browser smoke test when browser access is available; otherwise note
  the environment limitation without changing application behavior.
