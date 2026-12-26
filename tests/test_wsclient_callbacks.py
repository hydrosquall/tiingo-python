"""Offline checks for websocket-client's callback signatures."""

from unittest import TestCase, mock

from tiingo.wsclient import TiingoWebsocketClient


class TestWebsocketCallbacks(TestCase):
    def setUp(self):
        with mock.patch("tiingo.wsclient.websocket.WebSocketApp") as app:
            TiingoWebsocketClient(
                config={"authorization": "test-key"},
                endpoint="crypto",
                on_msg_cb=lambda message: None,
            )
            self.callbacks = app.call_args[1]
            self.ws = app.return_value
            self.ws.run_forever.assert_called_once_with()

    def test_error_callback_accepts_connection_and_error(self):
        error = RuntimeError("connection lost")
        with mock.patch("builtins.print") as printer:
            self.callbacks["on_error"](self.ws, error)
        printer.assert_called_once_with(error)

    def test_close_callback_accepts_status_and_message(self):
        self.callbacks["on_close"](self.ws, 1000, "normal closure")
        self.callbacks["on_close"](self.ws, None, None)
        self.callbacks["on_close"](self.ws)
