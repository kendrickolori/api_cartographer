from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Static, Button, Input
from textual.containers import Container

from components.input_bar import InputBar, RequestSent
from components.response_viewer import ResponseViewer, CloseResponseViewer
from lib.http import HTTPRequest, HTTPResponse


class APICartographer(App):
    TITLE = "API Cartographer"

    CSS = """
    Screen {
        layers: base overlay;
    }

    InputBar {
        border-top: tall $primary;
        background: $surface-darken-1;
        padding: 0 2;
    }

    /* ResponseViewer fills the available space */
    #response-viewer {
        display: none;
        width: 100%;
        height: 1fr;
        background: $background;
    }
    """

    def compose(self) -> ComposeResult:
        yield Header()
        yield ResponseViewer(id="response-viewer")
        yield InputBar()
        yield Footer()

    def on_mount(self) -> None:
        self.query_one("#url-input", Input).focus()

    def open_response_viewer(self) -> None:
        """Show the full response viewer"""
        viewer = self.query_one("#response-viewer", ResponseViewer)
        viewer.display = True
        
        # Ensure JSON tab is active
        try:
            viewer.activate_json_tab()
        except Exception as e:
            self.log.error(f"Failed to activate JSON tab: {e}")

    async def on_request_sent(self, event: RequestSent) -> None:
        """Handle request sent from input bar"""
        viewer = self.query_one("#response-viewer", ResponseViewer)
        
        # Open viewer if not already visible
        if not viewer.display:
            self.open_response_viewer()

        # Show loading state
        viewer.show_loading(event.method, event.url)

        try:
            # Map method to HTTP function
            request_func = {
                "GET": HTTPRequest.get,
                "POST": HTTPRequest.post,
                "PUT": HTTPRequest.put,
                "DELETE": HTTPRequest.delete,
                "PATCH": HTTPRequest.patch,
            }.get(event.method.upper())

            if not request_func:
                raise ValueError(f"Unsupported HTTP method: {event.method}")

            # Execute request
            response = await request_func(event.url)
            viewer.display_response(response)

            # Show notification
            severity = (
                "information" if response.is_success
                else "warning" if response.status_code < 500
                else "error"
            )
            self.notify(
                f"{response.status_code} {response.method}",
                severity=severity,
                timeout=3,
            )

        except Exception as exc:
            viewer.display_error(str(exc))
            self.notify(
                f"Request failed: {str(exc)[:50]}",
                severity="error",
                timeout=6
            )

        finally:
            # Re-enable send button
            self._reset_send_button()

    def _reset_send_button(self) -> None:
        """Reset the send button state after request completes"""
        try:
            send_btn = self.query_one("#send-button", Button)
            send_btn.disabled = False
            send_btn.label = "Send"
        except Exception as e:
            self.log.warning(f"Could not reset send button: {e}")

    def on_close_response_viewer(self, message: CloseResponseViewer) -> None:
        """Hide the response viewer"""
        viewer = self.query_one("#response-viewer", ResponseViewer)
        viewer.display = False

        # Focus URL input for convenience
        try:
            self.query_one("#url-input", Input).focus()
        except Exception:
            pass


if __name__ == "__main__":
    app = APICartographer()
    app.run()
