# components/input_bar.py

from textual.app import ComposeResult
from textual.message import Message
from textual.widgets import Select, Input, Button
from textual.containers import Vertical


class RequestSent(Message):
    """Posted when the user presses Send — carries method and URL"""

    def __init__(self, method: str, url: str) -> None:
        super().__init__()
        self.method = method
        self.url = url


class MethodChanged(Message):
    """Posted when the HTTP method is changed"""

    def __init__(self, method: str) -> None:
        super().__init__()
        self.method = method


class MethodSelect(Select):
    OPTIONS = [
        ("GET", "GET"),
        ("POST", "POST"),
        ("PUT", "PUT"),
        ("DELETE", "DELETE"),
        ("PATCH", "PATCH"),
    ]

    def __init__(self, **kwargs):
        super().__init__(self.OPTIONS, value="GET", **kwargs)

    def on_select_changed(self, event: Select.Changed) -> None:
        method = event.value or "GET"
        self.post_message(MethodChanged(method))


class URLInput(Input):
    def __init__(self, **kwargs):
        super().__init__(placeholder="Enter URL here...", id="url-input", **kwargs)


class SendButton(Button):
    def __init__(self, **kwargs):
        super().__init__(label="Send", variant="primary", **kwargs)


class InputBar(Vertical):
    """Vertical HTTP request input bar — no styling, fully reusable."""

    def compose(self) -> ComposeResult:
        yield MethodSelect(id="method-select")
        yield URLInput()
        yield SendButton(id="send-button")

    def on_select_changed(self, event: Select.Changed) -> None:
        if event.select.id != "method-select":
            return

        method = event.value or "GET"
        button = self.query_one("#send-button", Button)

        if method == "DELETE":
            button.variant = "error"
            button.label = "Send DELETE"
        elif method in ("POST", "PUT", "PATCH"):
            button.variant = "warning"
            button.label = f"Send {method}"
        else:
            button.variant = "primary"
            button.label = "Send GET"

        button.refresh()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id != "send-button":
            return

        method = self.query_one("#method-select", Select).value or "GET"
        url = self.query_one("#url-input", Input).value.strip()

        if not url:
            self.notify("Please enter a URL", severity="warning")
            return

        if not url.startswith(("http://", "https://")):
            url = "https://" + url
            self.query_one("#url-input").value = url

        button = event.button
        button.disabled = True
        button.label = "Sending..."
        button.refresh()

        self.post_message(RequestSent(method=method, url=url))
