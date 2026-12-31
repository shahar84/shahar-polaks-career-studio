import asyncio
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

from starlette.requests import Request

from exporter import server
from exporter.check import sample


class ExportTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        server.files.clear()
        server.recent.clear()

    async def test_expiry(self):
        with patch.object(server, "TTL", 0.1):
            result = await server.export_cv(server.CV(**sample), "docx")
            token = urlsplit(result["downloads"]["docx"]).path.split("/")[-1]
            request = Request({"type":"http", "path_params":{"key":token}})
            self.assertEqual((await server.download(request)).status_code, 200)
            await asyncio.sleep(.2)
            self.assertEqual((await server.download(request)).status_code, 404)
            self.assertNotIn(token, server.files)

    async def test_independent_links(self):
        first, second = await asyncio.gather(*[
            server.export_cv(server.CV(**sample), "docx") for _ in range(2)])
        self.assertNotEqual(first["downloads"], second["downloads"])

    async def test_partial_failure(self):
        with patch.object(server.render_cv, "export_pdf", side_effect=ValueError("private")):
            result = await server.export_cv(server.CV(**sample), "both")
            self.assertEqual(list(result["downloads"]), ["docx"])
            self.assertNotIn("private", result["warning"])
            with self.assertRaisesRegex(ValueError, "Conversion failed"):
                await server.export_cv(server.CV(**sample), "pdf")


if __name__ == "__main__":
    unittest.main()
