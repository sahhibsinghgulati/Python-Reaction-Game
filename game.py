# reaction_game.py

import random
from datetime import datetime

from textual.app import App, ComposeResult
from textual.widgets import Button, Static
from textual.containers import Center
from textual.reactive import reactive


class ReactionGameApp(App):
    CSS = """
    #reaction-button {
        background: red;
        color: white;
        border: none;
        width: 30;
        height: 5;
        content-align: center middle;
    }

    #reaction-button.ready {
        background: green;
        color: black;
    }

    #result {
        padding-top: 2;
        text-align: center;
    }
    """

    is_ready = reactive(False)
    start_time = reactive(None)
    result_displayed = reactive(False)

    def compose(self) -> ComposeResult:
        yield Center(
            Button("Wait for Green", id="reaction-button"),
        )
        yield Center(Static("", id="result"))

    def on_mount(self) -> None:
        delay = random.uniform(2, 5)
        self.set_timer(delay, self.turn_green)

    def turn_green(self) -> None:
        button = self.query_one("#reaction-button", Button)
        button.label = "Click!"
        button.add_class("ready")
        self.start_time = datetime.now()
        self.is_ready = True

    def on_button_pressed(self, event: Button.Pressed) -> None:
        button = event.button
        result_display = self.query_one("#result", Static)

        if self.result_displayed:
            return

        if not self.is_ready:
            button.label = "Too Early!"
            button.styles.background = "yellow"
            button.styles.color = "black"
            result_display.update("You clicked too soon! Try again.")
            self.result_displayed = True
        else:
            end_time = datetime.now()
            reaction_time = (end_time - self.start_time).total_seconds() * 1000
            button.label = f"{int(reaction_time)} ms"
            result_display.update(f"Your reaction time: {int(reaction_time)} ms")
            self.result_displayed = True

        self.set_timer(3, self.exit)

if __name__ == "__main__":
    ReactionGameApp().run()
