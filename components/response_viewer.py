# components/response_viewer.py

from pathlib import Path
from textual.app import ComposeResult
from textual.message import Message
from textual.widgets import Tabs, Tab, Static, Button
from textual.containers import Vertical,Container, Horizontal, VerticalScroll
import json

from lib.http import HTTPResponse


class CloseResponseViewer(Message):
    """Message posted when the user wants to close the response viewer"""
    pass


class ResponseViewer(Container):
    """Full-featured widget for displaying HTTP responses with JSON, Raw, and Headers tabs"""

    # All styling is now inline — no external CSS file
    CSS = """
    ResponseViewer {
        layout: vertical;
        background: $surface;
        height: 100%;
        width: 100%;
    }

    /* Top bar with title and close button */
    #top-bar {
        height: 3;
        background: $surface-darken-1;
        border-bottom: tall $primary;
        padding: 0 2;
        align-horizontal: left;
        justify-horizontal: space-between;
        align-vertical: middle;
    }

    #viewer-title {
        color: $primary;
        text-style: bold;
    }

    #close-response-btn {
        min-width: 14;
    }

    /* Tabs row - fixed height */
    #response-tabs {
        height: 3;
        background: $surface;
        border-bottom: thin $surface-darken-2;
    }

    /* Scrollable content area - takes all remaining space */
    #response-content {
        height: 1fr;
        overflow-y: auto;
        overflow-x: auto;
        background: $surface;
        padding: 1 2;
    }

    /* Individual content panels */
    .content-area {
        width: 100%;
    }
    """

    # Constants
    MAX_BODY_SIZE = 1_000_000  # 1MB limit for display
    TRUNCATION_MESSAGE = "\n\n[dim italic]... (truncated)[/]"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.current_response: HTTPResponse | None = None
        self._is_mounted = False

    def compose(self) -> ComposeResult:
        # Top bar

        # Tabs
        yield Tabs(
            Tab("JSON", id="tab-json"),
            Tab("Raw", id="tab-raw"),
            Tab("Headers", id="tab-headers"),
            id="response-tabs",
        )

        # Scrollable content
        with VerticalScroll(id="response-content"):
            yield Static("", id="content-json", classes="content-area")
            yield Static("", id="content-raw", classes="content-area")
            yield Static("", id="content-headers", classes="content-area")
            yield Static(
                "No response yet. Send a request to see results here.",
                id="content-placeholder",
                classes="content-area",
            )

        with Horizontal(id="top-bar"):
            # yield Static("Response Viewer", id="viewer-title")
            yield Button("✕ Close", id="close-response-btn", variant="error")
                                            

    def on_mount(self) -> None:
        self._is_mounted = True
        self.call_after_refresh(self.show_placeholder)

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "close-response-btn":
            self.post_message(CloseResponseViewer())

    def on_tabs_tab_activated(self, event: Tabs.TabActivated) -> None:
        self.update_content()

    def show_loading(self, method: str, url: str) -> None:
        self.current_response = None
        loading_text = (
            f"[bold cyan]Requesting[/] {method} {url}\n\n"
            "[dim]Waiting for response...[/]"
        )
        self._set_active_content("placeholder", loading_text)

    def show_placeholder(self) -> None:
        if not self._is_mounted:
            return
        self._set_active_content(
            "placeholder",
            "No response yet. Send a request to see results here."
        )

    def display_response(self, response: HTTPResponse) -> None:
        self.current_response = response
        self.update_content()

        if self._is_json_response(response):
            try:
                tabs = self.query_one("#response-tabs", Tabs)
                tabs.active = "tab-json"
            except Exception as e:
                self.log.error(f"Failed to activate JSON tab: {e}")

    def display_error(self, error_msg: str) -> None:
        self.current_response = None
        error_text = f"[red bold]Request Failed[/]\n\n[red]{error_msg}[/]"
        self._set_active_content("placeholder", error_text)

    def update_content(self) -> None:
        if not self.current_response:
            self.show_placeholder()
            return

        response = self.current_response
        header_line = self._format_response_header(response)

        # Pre-render all tab contents
        self._set_active_content("json", self._render_json(response, header_line))
        self._set_active_content("raw", self._render_raw(response, header_line))
        self._set_active_content("headers", self._render_headers(response, header_line))

        # Show active tab
        try:
            tabs = self.query_one("#response-tabs", Tabs)
            active_tab_id = tabs.active or "tab-json"
            content_key = active_tab_id.replace("tab-", "")
        except Exception:
            content_key = "json"

        for cid in ["json", "raw", "headers", "placeholder"]:
            try:
                widget = self.query_one(f"#content-{cid}", Static)
                widget.display = (cid == content_key)
            except Exception:
                pass

        # Scroll to top
        try:
            scroll = self.query_one("#response-content", VerticalScroll)
            scroll.scroll_home(animate=False)
        except Exception:
            pass

    def _set_active_content(self, content_type: str, text: str) -> None:
        try:
            widget = self.query_one(f"#content-{content_type}", Static)
            widget.update(text)
        except Exception as e:
            self.log.error(f"Failed to update content-{content_type}: {e}")

    def _format_response_header(self, response: HTTPResponse) -> str:
        color = "green" if 200 <= response.status_code < 300 else "yellow" if 400 <= response.status_code < 500 else "red"
        return (
            f"[{color} bold]{response.status_code}[/] {response.method} {response.url}\n"
            f"[dim]{response.elapsed_ms:.0f}ms • {response.timestamp.strftime('%H:%M:%S')}[/]\n\n"
        )

    def _is_json_response(self, response: HTTPResponse) -> bool:
        if response.content_type and "json" in response.content_type.lower():
            return True
        if response.body:
            try:
                json.loads(response.body[:1000])
                return True
            except (json.JSONDecodeError, ValueError, TypeError):
                pass
        return False

    def _truncate_if_needed(self, text: str) -> str:
        if len(text) > self.MAX_BODY_SIZE:
            return text[:self.MAX_BODY_SIZE] + self.TRUNCATION_MESSAGE
        return text

    def _render_json(self, response: HTTPResponse, header: str) -> str:
        body = response.body or "{}"
        try:
            parsed = json.loads(body)
            pretty = json.dumps(parsed, indent=2, ensure_ascii=False)
            body_text = f"[cyan]{self._truncate_if_needed(pretty)}[/]"
        except json.JSONDecodeError as e:
            body_text = (
                f"[red bold]Invalid JSON[/]\n"
                f"[dim]Error at line {e.lineno}, column {e.colno}: {e.msg}[/]\n\n"
                f"{self._truncate_if_needed(body)}"
            )
        except Exception as e:
            self.log.error(f"JSON error: {e}")
            body_text = f"[red]Error parsing JSON: {type(e).__name__}[/]"
        return header + "[bold]Pretty JSON:[/]\n\n" + body_text

    def _render_raw(self, response: HTTPResponse, header: str) -> str:
        body = "[dim](empty body)[/]" if not response.body else self._truncate_if_needed(response.body)
        return header + "[bold]Raw Body:[/]\n\n" + body

    def _render_headers(self, response: HTTPResponse, header: str) -> str:
        lines = [header, "[bold]Headers:[/]\n"]
        if not response.headers:
            lines.append("[dim](no headers)[/]")
        else:
            for key in sorted(response.headers.keys(), key=str.lower):
                lines.append(f"[dim]{key}:[/] {response.headers[key]}")
        return "\n".join(lines)
