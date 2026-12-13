# Switchyard

An original, procedural GitHub profile. Its signature artwork is a 64-route switching fabric rendered in SVG using a three-dimensional orthographic projection. The route field is illustrative, not live traffic. Small packets animate along the paths. No external libraries, fonts, widgets or services are needed.

The compact profile header uses an outlined, monospace card: identity and flow artwork on the left, with About, Stack and Elsewhere on the right. Mobile has its own composition with the name beside the flow and the profile details below. Actual Email and LinkedIn links are provided beneath the project panels, since text within an SVG image is not individually clickable on GitHub.

On image load, the flow draws itself in the center, expands briefly, then shrinks and moves into its resting position. The border and profile text appear as it settles. This introduction runs once (4.6 seconds on desktop, 3.45 seconds on mobile); the small packets continue moving afterward. The image dimensions stay fixed throughout. With reduced motion enabled, the completed card appears immediately and packets are hidden. The SVG contains its own CSS and SMIL animation; no JavaScript or external service runs in the README. Fresh `profile-intro-*` asset paths avoid reusing the previous header's cached images.

## Publish

1. Create a public repository called `Josephalexander06` in your `Josephalexander06` account if it does not already exist.
2. Copy `README.md`, `assets/` and `tools/` to its root and commit them.
3. Open your GitHub profile and inspect both themes, mobile and animation. The supplied PNG previews are static SVG renders. Check responsive image selection and animation on GitHub.

## Featured projects

- [URL Shortener](https://github.com/Josephalexander06/URL_Shorten): short links, Redis-cached redirects and visit analytics. Stack: FastAPI, PostgreSQL, Redis. The illustration uses an example destination, sample alias and the documented HTTP 307 redirect.
- [BookMyVenue](https://github.com/Josephalexander06/BookMyVenue): venue discovery and booking for local communities. Stack: FastAPI, PostgreSQL. Credited as a WeCode community project; this is distinct from the private Campus Venue repository.

Both repository links were checked for this revision. Email and LinkedIn are retained from the existing public profile. The illustrations are conceptual: the schedule does not expose real availability and the animated packets are not live traffic. No employment, individual ownership of the community project, performance or production-uptime claims are made.

## Regenerate

Run `python3 tools/generate.py` (Python standard library only). Edit the generator rather than the output SVGs. It writes the README, local preview, and light/dark desktop and mobile SVG assets for the hero and both projects. All text remains inside the SVGs with accessible alternative text in the README; the artwork remains legible without animation.

Panels are centered and capped at 800 px, while narrower screens retain the readable mobile artwork. Theme selection uses GitHub's `#gh-light-mode-only` and `#gh-dark-mode-only` link fragments; the pictures contain only width queries. Keep those choices separate: GitHub can rewrite combined theme and width queries and accidentally enlarge the mobile artwork on desktop. Change `PANEL_WIDTH` in the generator to adjust the desktop display size.
