import importlib.util
import os
from pathlib import Path
from unittest import TestCase
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("maintenance_server", ROOT / "app/server.py")
server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server)


class Maintenance(TestCase):
    def test_default_off(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertFalse(server.maintenance_enabled())

    def test_http_and_weather_block_before_side_effects(self):
        handler = object.__new__(server.Handler)
        handler.path = "/api/dashboard"
        handler.reply = Mock()
        with patch.dict(os.environ, {"AMPERSIGHT_MAINTENANCE": "true"}):
            handler.do_GET()
            self.assertEqual(handler.reply.call_args.args[0], 503)
            handler.path = "/api/import"
            handler.do_POST()
            self.assertEqual(handler.reply.call_args.args[0], 503)
            with patch.object(
                server.enrichment, "connect", side_effect=AssertionError("No writes")
            ):
                self.assertFalse(server.enrichment.refresh_weather())
