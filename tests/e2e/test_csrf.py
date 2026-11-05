"""End-to-end test of an htmx request blocked by an invalid CSRF token."""

from playwright.sync_api import expect
from werkzeug.datastructures import MultiDict
from wtforms import StringField
from wtforms.csrf.session import SessionCSRF

from wtforms_htmx import HtmxForm


class _Form(HtmxForm):
    class Meta:
        csrf = True
        csrf_class = SessionCSRF
        csrf_secret = b"secret"

    name = StringField()


def test_invalid_csrf_token_leaves_the_page_as_it_is(page, htmx_version):
    """The empty 400 response of a blocked request swaps nothing."""
    source = (
        {"HX-Source": "input#name"} if htmx_version == 4 else {"HX-Trigger": "name"}
    )
    form = _Form(
        MultiDict({"name": "new"}),
        meta={"csrf_context": {}},
        headers={"HX-Request": "true", **source},
    )
    result = form.partial()
    assert result.status == 400
    page.route(
        "**/csrf",
        lambda route: route.fulfill(
            status=result.status,
            content_type="text/html",
            body=result.body,
            headers=dict(result.headers),
        ),
    )
    page.evaluate(
        """() => {
            const host = document.createElement("div");
            host.innerHTML = `
                <input id="name" value="old">
                <button id="go" hx-post="/csrf" hx-target="#name"
                        hx-swap="outerHTML">Go</button>`;
            document.body.appendChild(host);
            htmx.process(host);
        }"""
    )

    with page.expect_response("**/csrf"):
        page.locator("#go").click()

    page.wait_for_timeout(200)
    expect(page.locator("#name")).to_have_value("old")
