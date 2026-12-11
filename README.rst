PennyLane Sphinx Theme
######################

.. header-start-inclusion-marker-do-not-remove

The **PennyLane Sphinx Theme** is a Sphinx theme used for open-source PennyLane
software projects hosted on https://pennylane.ai. It extends the Xanadu Sphinx Theme
with PennyLane-specific default settings and configurations.

To update the PennyLane navigation bar (navbar) and footer, please see the files
``pennylane_sphinx_theme/footer.py`` and ``pennylane_sphinx_theme/navbar.py``.

To update the copy shown in the dismissible toast "coach mark" (e.g. for a
survey or campaign promotion), please see
``pennylane_sphinx_theme/coach_marks.py``. This copy is kept in sync by hand
with the `portal's coach mark content
<https://github.com/XanaduAI/pennylane.ai-react/blob/master/packages/shared-content/README.md#coach-marks>`__
(``coach-marks.ts``) — when updating one, update the other to match.

To update the dismissible banner below the navigation bar, edit
``pennylane_sphinx_theme/announcements.py``. See the announcement editing guide below.

For more details, please see the
`Xanadu Sphinx Theme documentation <https://xanadu-sphinx-theme.readthedocs.io/en/latest/>`__.

.. header-end-inclusion-marker-do-not-remove


Installation
============

.. installation-start-inclusion-marker-do-not-remove

The PennyLane Sphinx Theme requires Python 3.7 or later. The latest version of the
theme can be installed directly using ``pip``:

.. code-block:: bash

    pip install pennylane-sphinx-theme


.. installation-end-inclusion-marker-do-not-remove


Getting Started
===============

.. getting-started-start-inclusion-marker-do-not-remove

Once installed, simply add or modify the following variables of your Sphinx
``conf.py`` configuration file to start using the PennyLane Sphinx Theme:

.. code-block:: python

    from pennylane_sphinx_theme import templates_dir
    templates_path = [templates_dir()]

    html_theme = "pennylane"

    html_theme_options = {
        "navbar_name": "Example Project"
    }

.. getting-started-end-inclusion-marker-do-not-remove

Configuration
=============

.. configuration-start-inclusion-marker-do-not-remove

The PennyLane Sphinx Theme supports the same configration options as
the Xanadu Sphinx Theme. For more details, please see the
`Xanadu Sphinx Theme documentation <https://xanadu-sphinx-theme.readthedocs.io/en/latest/>`__.

.. configuration-end-inclusion-marker-do-not-remove

Announcement banner
===================

Edit ``ANNOUNCEMENT_BANNER`` in ``pennylane_sphinx_theme/announcements.py`` to
change the default campaign. Content lives separately from its template and
styles, following the coach mark pattern:

.. code-block:: python

    ANNOUNCEMENT_BANNER = {
        "enabled": True,
        "body": [
            "Something big is coming to PennyLane → ",
            {
                "type": "link",
                "text": "Subscribe to our newsletter",
                "href": "https://example.com/newsletter",
            },
        ],
        # Optional: use an ISO 8601 date and time with a timezone.
        "expiryDateTime": "2027-01-15T14:00:00Z",
    }

* Change the strings in ``body`` to edit the message. Preserve spaces between
  text and links. Text is escaped; HTML and Markdown are not interpreted.
* A link supports ``text``, ``href``, and optional ``isExternal: True`` to open
  a new tab. Use full URLs for destinations shared across documentation projects.
* Set ``enabled`` to ``False`` or ``body`` to an empty list to hide the banner.
* Optional ``expiryDateTime`` hides the banner according to the visitor's clock,
  including on already-built pages. Remove it for a campaign without a deadline.
* The close button hides the banner for the browser tab's session, including
  subsequent pages and campaigns on the same origin, matching the website.

The banner sits below the navbar, wraps on narrow screens, and adjusts content
and coach mark spacing to its measured height. Navigation menus open over it.

Project-specific overrides go in ``conf.py``:

.. code-block:: python

    html_theme_options = {
        "announcement_banner": False,  # Disable the default campaign.
    }

Omitting the option selects the default campaign. An empty string or dictionary
also disables it. Supply a dictionary with the same structure as above to replace
the campaign, or a plain string for a text-only message. The original ``text``,
``href``, ``link_text``, and ``badge`` dictionary fields remain accepted; a legacy
badge is rendered as ordinary text to match the website design.

For a shared website campaign, coordinate the corresponding update to
``packages/shared-content/src/content/banner.ts`` in ``pennylane.ai-react``.
Synchronization is manual, as with coach marks. Open a PR with the content changes,
preview desktop and mobile layouts, verify the links and dismissal, then follow
the theme release process and rebuild the consuming documentation. Content edits
are not fetched live from a CMS.

Directives
==========

.. directives-start-inclusion-marker-do-not-remove

The PennyLane Sphinx Theme provides various directives.

For more details, please see the
`Xanadu Sphinx Theme documentation <https://xanadu-sphinx-theme.readthedocs.io/en/latest/>`__.


.. directives-end-inclusion-marker-do-not-remove

Release
============

.. release-start-inclusion-marker-do-not-remove

1. Make a PR with the desired changes to the PST (pennylane-sphinx-theme).
    - Don’t forget to update the ``CHANGELOG``!
    - Merge in your PR once it is approved.
2. Prepare the PST for release.
    - Once PR is merged it will trigger the `Pre-Release Version Bump <https://github.com/PennyLaneAI/pennylane-sphinx-theme/actions/workflows/pre_release_version_bump.yml>`__ workflow.
    - The workflow will open a PR ``Pre-release version bump to X.Y.Z``. Adjust the release version number as necessary.
    - Merge in the ``Pre-release version bump to X.Y.Z`` PR.
3. Release a new version of the PST.
    - Once ``Pre-release version bump to X.Y.Z`` PR is merged in it will automatically create new release of PST.
    - It will also run the `Post-Release Version Bump <https://github.com/PennyLaneAI/pennylane-sphinx-theme/actions/workflows/post_release_version_bump.yml>`__ workflow. 
    - The workflow will open a ``Post-release version bump to X.Y.Z`` PR that can be merged in ``master`` to increment the version for next release.

.. release-end-inclusion-marker-do-not-remove

Support
=======

.. support-start-inclusion-marker-do-not-remove

- **Source Code:** https://github.com/XanaduAI/pennylane-sphinx-theme
- **Issue Tracker:** https://github.com/XanaduAI/pennylane-sphinx-theme/issues

If you are having issues, please let us know by posting the issue on our Github
issue tracker.

.. support-end-inclusion-marker-do-not-remove

License
=======

.. license-start-inclusion-marker-do-not-remove

The PennyLane Sphinx Theme is **free** and **open source**, released under the
`Apache License, Version 2.0 <https://www.apache.org/licenses/LICENSE-2.0>`_.

.. license-end-inclusion-marker-do-not-remove
