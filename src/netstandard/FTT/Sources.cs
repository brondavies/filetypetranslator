using Newtonsoft.Json;
using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Net.Http;
using System.Text.RegularExpressions;
using System.Threading.Tasks;
using System.Xml;
using System.Xml.Serialization;

namespace FTT
{
    class Sources
    {
        const string freedesktopUrl = "https://gitlab.freedesktop.org/xdg/shared-mime-info/-/raw/master/data/freedesktop.org.xml.in";
        const string mimedbJsonUrl = "https://raw.githubusercontent.com/jshttp/mime-db/master/db.json";

        public static async Task Parse(params Type[] generators)
        {
            MimeInfo info = null;
            MimeDbInfoDict mimedb = null;
            using (HttpClient client = new HttpClient())
            {
                XmlSerializer serializer = new XmlSerializer(typeof(MimeInfo));
                // The freedesktop source declares an internal DTD subset. The .NET
                // Framework XmlSerializer parsed that by default, .NET prohibits DTDs
                // unless asked. XmlResolver stays null so no external entity is ever
                // fetched - only the inline subset is read.
                XmlReaderSettings settings = new XmlReaderSettings
                {
                    DtdProcessing = DtdProcessing.Parse,
                    XmlResolver = null,
                };
                using (Stream stream = await client.GetStreamAsync(freedesktopUrl))
                using (XmlReader reader = XmlReader.Create(stream, settings))
                {
                    info = (MimeInfo)serializer.Deserialize(reader);
                }
                mimedb = JsonConvert.DeserializeObject<MimeDbInfoDict>(await client.GetStringAsync(mimedbJsonUrl));
            }

            List<MimeType> mimetypes = new List<MimeType>();
            ParseMimeInfo(info, mimetypes);
            ParseMimeDbInfo(mimedb, mimetypes);
            // Ordinal, not the default culture-sensitive comparer: .NET 5+ sorts with
            // ICU where .NET Framework used Windows NLS, and the two disagree on
            // extensions containing punctuation (e.g. "n-gage"). Ordinal keeps the
            // generated output byte-identical across runtimes, cultures and ICU versions.
            mimetypes = mimetypes.OrderBy(m => m.extensions.First(), StringComparer.Ordinal).ToList();

            foreach(var type in generators)
            {
                var generator = Activator.CreateInstance(type) as ICodeGenerator;
                generator.GenerateFileStart();
                generator.GenerateConstants(mimetypes);
                
                //GetMimeTypeInternal
                generator.GenerateBeginFunction();
                foreach (var mt in mimetypes)
                {
                    generator.GenerateFunctionBody(mt);
                }
                generator.GenerateEndFunction();
                
                // GetMimeTypeFileExtensionsInternal
                generator.GenerateBeginFunction2();
                foreach (MimeType mt in mimetypes)
                {
                    generator.GenerateFunctionBody2(mt);
                }
                generator.GenerateEndFunction2();
                generator.GenerateFileEnd();
                generator.Finish();
            }
        }

        private static void ParseMimeInfo(MimeInfo info, List<MimeType> mimetypes)
        {
            foreach (mimeinfoMimetype item in info.Items)
            {
                if (item.glob != null && !string.IsNullOrEmpty(item.type))
                {
                    bool added = false;
                    item.type = item.type.ToLowerInvariant().Trim();
                    MimeType mimeType = mimetypes.Find(t => t.type == item.type) ?? new MimeType();
                    foreach (var glob in item.glob)
                    {
                        string extension = CleanExtension(glob.pattern);
                        if (!string.IsNullOrEmpty(extension) && !mimetypes.Exists(m => m.extensions.Contains(extension)) && !mimeType.extensions.Contains(extension))
                        {
                            added = mimeType.type == null;
                            mimeType.extensions.Add(extension);
                        }
                    }
                    if (added)
                    {
                        mimeType.type = item.type;
                        mimeType.comment = item._comment;
                        mimetypes.Add(mimeType);
                    }
                }
            }
        }

        private static void ParseMimeDbInfo(MimeDbInfoDict dict, List<MimeType> mimetypes)
        {
            foreach (var entry in dict)
            {
                bool added = false;
                var type = entry.Key;
                var item = entry.Value;
                type = type.ToLowerInvariant().Trim();
                MimeType mimeType = mimetypes.Find(t => t.type == type) ?? new MimeType();
                if (item.extensions != null)
                { 
                    foreach (var extension in item.extensions)
                    {
                        if (!string.IsNullOrEmpty(extension) && !mimetypes.Exists(m => m.extensions.Contains(extension)) && !mimeType.extensions.Contains(extension))
                        {
                            added = mimeType.type == null;
                            mimeType.extensions.Add(extension);
                        }
                    }
                    if (added)
                    {
                        mimeType.type = type;
                        mimeType.comment = item.source;
                        mimetypes.Add(mimeType);
                    }
                }
            }
        }

        static readonly Regex cleanregex = new Regex("[^a-z0-9]");
        private static string CleanExtension(string ext)
        {
            return cleanregex.Replace(ext.ToLowerInvariant().Trim(), "");
        }
    }
}
