Changes
=======

Version 0.2.0
-------------

Unreleased

- htmx 4 support requires htmx 4.0.1 or later. Buttons no longer get an
  ``hx-vals`` attribute, so on htmx 4.0.0 a button that sends its own
  request does not post its name and value. On htmx 4, a button with a
  trigger declaration must be a submit button: a ``type="button"``
  button does not post them either, so its callback does not run.
- The form checks the CSRF token while it is built only when the request
  fires one of its trigger declarations or validates one of its fields
  inline. On a page with several forms, the forms that were not posted
  no longer show a CSRF error. In the other cases, the CSRF field has no
  error until :meth:`~wtforms.form.Form.validate` runs. Code that read
  ``form.csrf_token.errors`` right after building the form must call
  :meth:`~wtforms.form.Form.validate` instead.
- When an invalid CSRF token blocks an htmx request,
  :meth:`~wtforms_htmx.HtmxFormMixin.partial` returns an empty 400
  response that leaves the page as it is. Before, it returned ``None``,
  and the full page of the view replaced the field. The new
  :attr:`HtmxResponse.status <wtforms_htmx.HtmxResponse.status>` holds
  the status: pass it to the framework response. htmx then fires its
  error events.

Version 0.1.3
-------------

Released 2026-10-25

- A field with a selector target and a field target on the same event
  sends one request instead of two.
- On htmx 2, a link or a button inside a field no longer inherits the
  htmx attributes of the field, such as its target or its form values.

Version 0.1.2
-------------

Released 2026-10-25

- A field that sends the request for its targets, for instance on
  ``change``, keeps the changes made while the request was in flight.
  It is no longer re-rendered, unless it validates inline.
- A new event aborts the request in flight, so fast typing or ticking
  shows the last state.
- Out-of-band extras come in ``<hx-partial>`` elements on htmx 4 and in
  ``<template>`` elements on htmx 2. A target rendered as a table part,
  such as a ``<tbody>``, is now swapped too.
- ``value_add`` does not add a value that is already selected.
- ``on=`` accepts several events, separated by commas, for instance
  ``on="input delay:200ms, focus"``.

Version 0.1.1
-------------

Released 2026-10-24

- A :class:`~wtforms.fields.BooleanField` validates inline when it is
  checked or unchecked.
- File and hidden inputs, including the CSRF token, no longer validate
  inline.

Version 0.1.0
-------------

Released 2026-10-23

- Initial release.
