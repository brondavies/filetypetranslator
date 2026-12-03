"""Test suite for the fttlib Python build.

Run from src/python with:

    python -m unittest discover -s test -t test
"""
import os
import sys
import unittest

# Put src/python on the path so this file works both under unittest discovery
# and when run directly (python test/test_ftt.py).
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fttlib import FTT

FileCategory = FTT.FileCategory


class GetMimeTypeTests(unittest.TestCase):
    def test_known_extension(self):
        self.assertEqual(FTT.getMimeType("example.txt"), "text/plain")
        self.assertEqual(FTT.getMimeType("example.jpg"), "image/jpeg")
        self.assertEqual(FTT.getMimeType("example.mp3"), "audio/mpeg")
        self.assertEqual(FTT.getMimeType("example.zip"), "application/zip")
        self.assertEqual(FTT.getMimeType("example.pdf"), "application/pdf")
        self.assertEqual(
            FTT.getMimeType("example.docx"),
            "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        )

    def test_full_path(self):
        self.assertEqual(FTT.getMimeType("Path/To/My/File.doc"), "application/msword")

    def test_prefers_primary_type_over_fallbacks_and_overrides(self):
        self.assertEqual(FTT.getMimeType("example.cpio"), "application/x-cpio")
        self.assertEqual(FTT.getMimeType("example.md"), "text/markdown")
        self.assertEqual(FTT.getMimeType("example.ts"), "application/typescript")

    def test_uses_last_extension(self):
        self.assertEqual(FTT.getMimeType("archive.tar.gz"), "application/gzip")
        self.assertEqual(FTT.getMimeType("My.Folder/notes.txt"), "text/plain")
        self.assertEqual(FTT.getFileCategory("archive.tar.gz"), FileCategory.Archive)

    def test_bare_extension(self):
        self.assertEqual(FTT.getMimeType("txt"), "text/plain")

    def test_unknown_extension_returns_none(self):
        self.assertIsNone(FTT.getMimeType("example.unknown"))

    def test_is_case_insensitive(self):
        self.assertEqual(FTT.getMimeType("EXAMPLE.TXT"), "text/plain")
        self.assertEqual(FTT.getMimeType("TXT"), "text/plain")
        self.assertEqual(FTT.getMimeType("Path/To/My/FILE.DOC"), "application/msword")


class GetMimeTypeFileExtensionsTests(unittest.TestCase):
    def test_known_mime_type(self):
        self.assertEqual(FTT.getMimeTypeFileExtensions("text/csv"), ["csv"])

    def test_preferred_extension_is_first(self):
        self.assertEqual(FTT.getMimeTypeFileExtensions("text/plain")[0], "txt")
        self.assertEqual(FTT.getMimeTypeFileExtensions("image/jpeg")[0], "jpg")

    def test_unknown_mime_type_returns_empty_list(self):
        self.assertEqual(FTT.getMimeTypeFileExtensions("invalid/mime"), [])


class GetFileCategoryTests(unittest.TestCase):
    def test_known_extensions(self):
        cases = {
            "example.zip": FileCategory.Archive,
            "example.mp3": FileCategory.Audio,
            "example.js": FileCategory.Code,
            "example.docx": FileCategory.Document,
            "example.jpg": FileCategory.Image,
            "example.pdf": FileCategory.PDF,
            "example.pptx": FileCategory.Presentation,
            "example.xlsx": FileCategory.Spreadsheet,
            "example.txt": FileCategory.Text,
        }
        for file_name, expected in cases.items():
            with self.subTest(file_name=file_name):
                self.assertEqual(FTT.getFileCategory(file_name), expected)

    def test_unknown_extension_falls_back_to_binary(self):
        self.assertEqual(FTT.getFileCategory("example.unknown"), FileCategory.Binary)

    def test_is_case_insensitive(self):
        self.assertEqual(FTT.getFileCategory("EXAMPLE.JPG"), FileCategory.Image)

    def test_modern_and_less_common_formats(self):
        cases = {
            "svg": "Image", "heic": "Image", "avif": "Image", "cr2": "Image",
            "opus": "Audio", "mid": "Audio", "qt": "Video", "asf": "Video",
            "xz": "Archive", "zst": "Archive", "md": "Text", "vtt": "Text",
            "h": "Code", "ts": "Code", "html": "Code", "yaml": "Code",
            "eml": "Document", "odp": "Presentation", "sdd": "Presentation", "xlsm": "Spreadsheet",
            "gpx": "Binary",
        }
        for ext, category in cases.items():
            with self.subTest(ext=ext):
                self.assertEqual(FTT.getFileCategory("example." + ext), FileCategory[category])

    def test_falls_back_to_mime_type_family(self):
        self.assertEqual(FTT.getFileCategory("example.cgm"), FileCategory.Image)
        self.assertEqual(FTT.getFileCategory("example.adts"), FileCategory.Audio)
        self.assertEqual(FTT.getFileCategory("example.h261"), FileCategory.Video)


class FileCategoryTests(unittest.TestCase):
    def test_exposes_every_documented_category(self):
        self.assertEqual(
            [category.name for category in FileCategory],
            [
                "Archive", "Audio", "Binary", "Code", "Document",
                "Image", "PDF", "Presentation", "Spreadsheet", "Text", "Video",
            ],
        )


if __name__ == "__main__":
    unittest.main()
