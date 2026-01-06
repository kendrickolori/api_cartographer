from pathlib import Path
from textual.app import ComposeResult
from textual.message import Message
from textual.widgets import Tabs, Tab, Static, Button
from textual.containers import Container, Vertical


class CloseResponseViewer(Message):
    """Posted when user wants to close the response viewer"""

    pass


class ResponseViewer(Vertical):
    """Widget for displaying HTTP response in different formats"""

    CSS_PATH = Path(__file__).parent / "response_viewer.tcss"

    def compose(self) -> ComposeResult:
        yield Button(
            "✕ Close Response Viewer", id="close-response-btn", variant="error"
        )
        yield Tabs(
            Tab("JSON", id="tab-json"),
            Tab("Raw", id="tab-raw"),
            Tab("Headers", id="tab-headers"),
        )
        yield Container(
            Static("No response yet. Send a request to see results here."),
            id="response-content",
        )

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Handle close button press"""
        if event.button.id == "close-response-btn":
            self.post_message(CloseResponseViewer())

    def on_tabs_tab_activated(self, event: Tabs.TabActivated) -> None:
        """Handle tab switching"""
        # Will implement later when we have actual response data
        pass
