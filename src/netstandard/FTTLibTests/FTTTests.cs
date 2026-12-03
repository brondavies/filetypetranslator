using FTTLib;

namespace FTTLibTests;

[TestClass]
public class FTTTests
{
    [TestMethod]
    public void GetMimeType_ValidFileName_ReturnsMimeType()
    {
        string fileName = "example.txt";
        string mimeType = FTT.GetMimeType(fileName);
        Assert.AreEqual("text/plain", mimeType);
    }

    [TestMethod]
    public void GetMimeType_PrefersPrimaryTypeOverFallbacksAndOverrides()
    {
        Assert.AreEqual("application/x-cpio", FTT.GetMimeType("example.cpio"));
        Assert.AreEqual("text/markdown", FTT.GetMimeType("example.md"));
        Assert.AreEqual("application/typescript", FTT.GetMimeType("example.ts"));
    }

    [TestMethod]
    public void GetMimeType_MultipleDots_UsesLastExtension()
    {
        Assert.AreEqual("application/gzip", FTT.GetMimeType("archive.tar.gz"));
        Assert.AreEqual("text/plain", FTT.GetMimeType("My.Folder/notes.txt"));
        Assert.AreEqual(FileCategory.Archive, FTT.GetFileCategory("archive.tar.gz"));
    }

    [TestMethod]
    public void GetMimeType_InvalidFileName_ReturnsNoMimeType()
    {
        string fileName = "example.unknown";
        string mimeType = FTT.GetMimeType(fileName);
        Assert.AreEqual("", mimeType);
    }

    [TestMethod]
    public void GetMimeTypeFileExtensions_ValidMimeType_ReturnsExtensions()
    {
        string mimeType = "text/plain";
        string[] extensions = FTT.GetMimeTypeFileExtensions(mimeType);
        CollectionAssert.Contains(extensions, "txt");
    }

    [TestMethod]
    public void GetMimeTypeFileExtensions_InvalidMimeType_ReturnsEmptyArray()
    {
        string mimeType = "invalid/mime";
        string[] extensions = FTT.GetMimeTypeFileExtensions(mimeType);
        Assert.AreEqual(0, extensions.Length);
    }

    [TestMethod]
    public void GetFileCategory_ValidFileName_ReturnsFileCategory()
    {
        string fileName = "example.jpg";
        FileCategory category = FTT.GetFileCategory(fileName);
        Assert.AreEqual(FileCategory.Image, category);
    }

    [TestMethod]
    public void GetFileCategory_InvalidFileName_ReturnsBinaryCategory()
    {
        string fileName = "example.unknown";
        FileCategory category = FTT.GetFileCategory(fileName);
        Assert.AreEqual(FileCategory.Binary, category);
    }

    [TestMethod]
    [DataRow("svg", FileCategory.Image)]
    [DataRow("heic", FileCategory.Image)]
    [DataRow("avif", FileCategory.Image)]
    [DataRow("cr2", FileCategory.Image)]
    [DataRow("opus", FileCategory.Audio)]
    [DataRow("mid", FileCategory.Audio)]
    [DataRow("qt", FileCategory.Video)]
    [DataRow("asf", FileCategory.Video)]
    [DataRow("xz", FileCategory.Archive)]
    [DataRow("zst", FileCategory.Archive)]
    [DataRow("md", FileCategory.Text)]
    [DataRow("vtt", FileCategory.Text)]
    [DataRow("h", FileCategory.Code)]
    [DataRow("ts", FileCategory.Code)]
    [DataRow("html", FileCategory.Code)]
    [DataRow("yaml", FileCategory.Code)]
    [DataRow("eml", FileCategory.Document)]
    [DataRow("odp", FileCategory.Presentation)]
    [DataRow("sdd", FileCategory.Presentation)]
    [DataRow("xlsm", FileCategory.Spreadsheet)]
    [DataRow("gpx", FileCategory.Binary)]
    public void GetFileCategory_ModernAndLessCommonFormats(string extension, FileCategory expected)
    {
        Assert.AreEqual(expected, FTT.GetFileCategory("example." + extension));
    }

    [TestMethod]
    [DataRow("cgm", FileCategory.Image)]
    [DataRow("adts", FileCategory.Audio)]
    [DataRow("h261", FileCategory.Video)]
    public void GetFileCategory_UnlistedExtension_FallsBackToMimeTypeFamily(string extension, FileCategory expected)
    {
        Assert.AreEqual(expected, FTT.GetFileCategory("example." + extension));
    }
}
