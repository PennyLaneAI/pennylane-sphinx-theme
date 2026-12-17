## Release 0.37.0 (development release)

### Contributors

This release contains contributions from (in alphabetical order):

## Release 0.36.0 (current release)

### Improvements

- Disable the default newsletter announcement banner by clearing its content in
  `announcements.py`. Projects can still enable a custom banner through the
  `announcement_banner` theme option.
  [(#194)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/194)

### Contributors

This release contains contributions from (in alphabetical order):

## Release 0.35.0

### Features

- Add a website-style announcement banner below the navigation bar, with responsive
  wrapping and session dismissal. Edit campaign content in `announcements.py`, following
  the coach mark workflow, with optional expiry and project-specific `announcement_banner`
  overrides. The default campaign promotes newsletter sign-up; set the option to `False`
  to hide it. All banner rendering and layout integration live in PennyLane Sphinx Theme.

### Contributors

This release contains contributions from (in alphabetical order):

Isaac De Vlugt

## Release 0.34.0

### Improvements

- Update xanadu-sphinx-theme to version 0.26.0

### Contributors

This release contains contributions from (in alphabetical order):

## Release 0.33.0

### Features

- Added a dismissible toast coach mark for time-boxed campaigns (e.g. the QOSS
  survey). Copy, icon, delay, and in-body links live in
  `pennylane_sphinx_theme/coach_marks.py` and should be kept in sync with the
  portal's shared coach-mark content. A single `enabled` flag on that config
  turns the toast on or off for all PennyLane Sphinx docs. Rendering is provided
  by `xanadu-sphinx-theme`.

### Improvements

- Update xanadu-sphinx-theme to version 0.25.0

### Contributors

This release contains contributions from (in alphabetical order):

## Release 0.32.0

### Improvements

- Modernize GitHub Actions workflows (checkout, setup-python, release helpers) and switch PyPI uploads to Trusted Publishing (OIDC).
  [(#179)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/179)

### Contributors

This release contains contributions from (in alphabetical order):

[Ashish Kanwar Singh](https://github.com/ashishks0522)

## Release 0.31.0

### Bug fixes

- Removed duplicate "tensorflow" copy in the footer.
- Lowered the mobile/desktop breakpoint 1324px.

### Contributors

This release contains contributions from (in alphabetical order):

[Koeun Lee](https://github.com/koeun-lee)

## Release 0.30.0

### Contributors

This release contains contributions from (in alphabetical order):

[Koeun Lee](https://github.com/koeun-lee)

### Features

- Defined the navbar content for PennyLane's new global navbar, replacing the old dropdown structure with multi-column link sections (with icons) and featured/content/latest-release cards. The rendering templates live in `xanadu-sphinx-theme`.

## Release 0.29.0

### Features

- Update xanadu-sphinx-theme to version 0.19.0

### Contributors

This release contains contributions from (in alphabetical order):

## Release 0.28.0

### Contributors

This release contains contributions from (in alphabetical order):

## Release 0.27.0

### Features

- Update navbar and footer: rename "Quantum Compilation" to "Compilation Hub" for the compilation link, and add a new "Quantum Compilation" topic page link in the navbar

### Bug fixes

- Fix Read the Docs build failure by pinning `setuptools` to \<82 in doc requirements (setuptools 82+ removed `pkg_resources`, which the m2r2 extension requires)

### Contributors

This release contains contributions from (in alphabetical order):

[Ashish Kanwar Singh](https://github.com/ashishks0522)

## Release 0.26.0

### Features

- Updated the navbar to add new topic pages

### Contributors

This release contains contributions from (in alphabetical order):

[Josh Izaac](https://github.com/josh146)

## Release 0.25.0

### Features

- Update xanadu-sphinx-theme to version 0.17.0
- Remove TOC template to fallback to XST

### Contributors

This release contains contributions from (in alphabetical order):

[Ashish Kanwar Singh](https://github.com/ashishks0522)

## Release 0.24.0

### Features

- Update xanadu-sphinx-theme to version 0.16.0

### Contributors

This release contains contributions from (in alphabetical order):

[Ashish Kanwar Singh](https://github.com/ashishks0522)

## Release 0.23.0

### Contributors

This release contains contributions from (in alphabetical order):

## Release 0.22.0

### Contributors

This release contains contributions from (in alphabetical order):
- [Jon Toye](https://github.com/jontoye)

### Features

- Updates the navbar and footer links and labels
- Replaces the old Twitter logo with the new Twitter-X logo and updates all icon references to use Boxicons v3 instead of v2 for compatibility with [xanadu-sphinx-theme update](https://github.com/XanaduAI/xanadu-sphinx-theme/pull/93)

## Release 0.21.0

### Contributors

This release contains contributions from (in alphabetical order):
- [Runor Agbaire](https://github.com/runora95)

### Bug fixes

* Fix docs right sidebar contents menu to reference doctree [(#132)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/132)

* Fix docs right sidebar contents menu Contents header [(#136)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/136)

## Release 0.20.0

### Features

- Bump version of Xanadu Sphinx Theme to 0.14.0

### Contributors

This release contains contributions from (in alphabetical order):

[Ashish Kanwar Singh](https://github.com/ashishks0522).

## Release 0.19.0

### Features

- Bump version of Xanadu Sphinx Theme to 0.11.0

### Contributors

This release contains contributions from (in alphabetical order):

[Andrew Gardhouse](https://github.com/AndrewGardhouse).

## Release 0.18.0

### Features

- Bump version of Xanadu Sphinx Theme to 0.11.0

### Contributors

This release contains contributions from (in alphabetical order):

[Andrew Gardhouse](https://github.com/AndrewGardhouse).

## Release 0.17.0

### Features

- Bump version of Xanadu Sphinx Theme to 0.11.0

### Contributors

This release contains contributions from (in alphabetical order):

[Andrew Gardhouse](https://github.com/AndrewGardhouse).

## Release 0.16.0

### Features

- Fix upload action not triggering

### Contributors

This release contains contributions from (in alphabetical order):

[Ashish Kanwar Singh](https://github.com/ashishks0522).

 ## Release 0.15.0

### Features

### Contributors

This release contains contributions from (in alphabetical order):

## Release 0.14.0

### Contributors

This release contains contributions from (in alphabetical order):

[Ashish Kanwar Singh](https://github.com/ashishks0522).

### Features

- Streamlining release process for pennylane-sphinx-theme to automatically trigger pre-release workflow and package release.
- Added Andrew & Jon as codeowners for releases.

## Release 0.13.0

### Contributors

This release contains contributions from (in alphabetical order):

[Ashish Kanwar Singh](https://github.com/ashishks0522).

### Features

- Add links for compilation landing page in navbar and footer

## Release 0.12.0

### Contributors

This release contains contributions from (in alphabetical order):

[Ashish Kanwar Singh](https://github.com/ashishks0522).

### Features

- Update `/plugins` link to `/devices` in navbar and footer.

## Release 0.11.0

### Contributors

This release contains contributions from (in alphabetical order):

- [Andrew Gardhouse](https://github.com/AndrewGardhouse)

### Features

- Project filter is now passed to search options when `search_on_pennylane_ai` is `True`

## Release 0.10.0

### Contributors

This release contains contributions from (in alphabetical order):

- [Andrew Gardhouse](https://github.com/AndrewGardhouse)

### Features

- Update `name` in `setup.py` so the build does not use `-` in the name. This is to comply with [PEP 625](https://peps.python.org/pep-0625/), which is causing deprication warnings from PyPI
- Update year in footer
- Disable hotkeys in theme

## Release 0.9.0

### Contributors

This release contains contributions from (in alphabetical order):

[Ashish Kanwar Singh](https://github.com/ashishks0522).

### Bug Fixes
* Disabled the `search_on_pennylane_ai` configuration by default so that it can be enabled selectively in docs projects.
  [#85](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/85)

## Release 0.8.0

### Contributors

* [Alan Martin](https://github.com/alan-emartin)

### Bug Fixes
* Disabled the `pennylane-command-palette` because interfering hotkeys ('d', '/') from `read-the-docs` from `hotkey.js`.
  [#82](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/82)

## Release 0.7.1

### Contributors

* [Alan Martin](https://github.com/alan-emartin)

### Chore

* Bumped the Xanadu Sphinx Theme version to `0.7.1`.
  [#80](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/80)

## Release 0.7.0

### Contributors

### Features

* Configured and enabled `pennylane-command-palette`.
  [#77](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/77)

This release contains contributions from (in alphabetical order):

## Release 0.6.1

### Improvements

* Bumped the Xanadu Sphinx Theme version to `0.6.1`.
  [(#67)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/67)

### Contributors

This release contains contributions from (in alphabetical order):

[Mikhail Andrenkov](https://github.com/Mandrenkov).

## Release 0.6.0

* Remove `navbar_active_link` from theme options.
  [(#72)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/72)

### Contributors

This release contains contributions from (in alphabetical order):

[Ashish Kanwar Singh](https://github.com/ashishks0522).

## Release 0.5.9

### Improvements

* Update navbar & footer contents to be more researcher focused.
  [(#68)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/68)


### Contributors

This release contains contributions from (in alphabetical order):

[Ashish Kanwar Singh](https://github.com/ashishks0522).

## Release 0.5.8

### Improvements

* Removed the RSS feed icon from the footer.
  [(#65)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/65)

### Contributors

This release contains contributions from (in alphabetical order):

[Ashish Kanwar Singh](https://github.com/ashishks0522).

## Release 0.5.7

### Improvements

* Update the Codebook link in the navbar to not be treated as external.
  [(#63)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/63)

### Contributors

This release contains contributions from (in alphabetical order):

[Andrew Gardhouse](https://github.com/AndrewGardhouse).

## Release 0.5.6

### Improvements

* Update the Codebook links in the navbar and footer to use the new Codebook URLs.
  [(#60)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/60)

### Contributors

This release contains contributions from (in alphabetical order):

[Andrew Gardhouse](https://github.com/AndrewGardhouse).

## Release 0.5.5

### Improvements

* Added a link to navbar and footer for the PennyLane Features page.
  [(#54)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/49)

### Contributors

This release contains contributions from (in alphabetical order):

[Lucas Silbernagel](https://github.com/LucasSilbernagel).

## Release 0.5.4

### Improvements

* Added a link to navbar to the PennyLane Get Involved page.
  [(#49)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/49)

### Contributors

This release contains contributions from (in alphabetical order):

[Alan Martin](https://github.com/alan-emartin).

## Release 0.5.3

### Bug Fixes

* Fixed the 'Demos' link in the navbar.
  [(#47)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/47)

### Contributors

This release contains contributions from (in alphabetical order):

[Mikhail Andrenkov](https://github.com/Mandrenkov).

## Release 0.5.2

### Bug Fixes

* Removed version constraints from `docutils` in `setup.py`.
  [(#45)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/45)

### Contributors

This release contains contributions from (in alphabetical order):

[Mikhail Andrenkov](https://github.com/Mandrenkov).

## Release 0.5.1

### Bug Fixes

* Fixed the Discord link in the footer.
  [(#43)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/43)

### Contributors

This release contains contributions from (in alphabetical order):

[Mikhail Andrenkov](https://github.com/Mandrenkov).

## Release 0.5.0

### Improvements

* Bumped `pillow` to v10.0.1. [(#37)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/37)

* Bumped the XST version to v0.5.0. [(#40)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/40)

### Contributors

This release contains contributions from (in alphabetical order):

[Mikhail Andrenkov](https://github.com/Mandrenkov).

## Release 0.4.3

### Improvements

* Added links to the PennyLane Performance page in the navbar and footer.
  [(#35)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/35)

### Contributors

This release contains contributions from (in alphabetical order):

[Mikhail Andrenkov](https://github.com/Mandrenkov).

## Release 0.4.2

### Improvements

* Added a link to the PennyLane Challenges page in the navbar and footer.
  [(#33)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/33)

### Bug Fixes

* Removed a link to the PennyLane FAQ page from the footer.
  [(#33)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/33)

* Removed the "external" icon from the API and Catalyst links in the navbar.
  [(#33)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/33)

### Contributors

This release contains contributions from (in alphabetical order):

[Mikhail Andrenkov](https://github.com/Mandrenkov).

## Release 0.4.1

### Bug Fixes

* Updated the paths to the images in the navbar and footer to a pair of hosted assets.
  [(#30)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/30)

### Contributors

This release contains contributions from (in alphabetical order):

[Mikhail Andrenkov](https://github.com/Mandrenkov).

## Release 0.4.0

### Improvements

* Updated the navbar and footer configuration and styles to match the PennyLane website.
  [(#29)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/29)

### Contributors

This release contains contributions from (in alphabetical order):

[Mikhail Andrenkov](https://github.com/Mandrenkov).

## Release 0.3.8

### Contributors

This release contains contributions from (in alphabetical order):

## Release 0.3.7

### Improvements

* Bumped `wheel` to v0.38.1. [(#18)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/18)
* Remove deprecated `set-output` commands from workflow files.
  [(#25)](https://github.com/PennyLaneAI/pennylane-sphinx-theme/pull/25)

### Contributors

This release contains contributions from (in alphabetical order):

Vincent Michaud-Rioux

## Release 0.3.2

### Improvements

* Minor changes and bugfixes.

### Contributors

This release contains contributions from (in alphabetical order):

[Josh Izaac](https://github.com/josh146).

## Release 0.3.0

### New features since last release

* This is the initial public release.

### Contributors

This release contains contributions from (in alphabetical order):

[Josh Izaac](https://github.com/josh146).
