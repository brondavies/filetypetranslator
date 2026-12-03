using System.Collections.Generic;
using System.Linq;
using System.Text.RegularExpressions;

namespace FTT.generators
{
    public class CodeGeneratorBase
    {
        static readonly char[] numbers = new[] { '0', '1', '2', '3', '4', '5', '6', '7', '8', '9' };

        // Shared by all generators so every language gets the same names.
        static readonly Dictionary<string, string> constantNames = new Dictionary<string, string>();
        static readonly HashSet<string> usedNames = new HashSet<string>();

        // Cleaning strips punctuation, so distinct values can clash (audio/x-sf3 and
        // audio/x.sf3). Later values get a numeric suffix; the generators visit values
        // in sorted order, so the names are deterministic.
        protected static string GetConstantFor(string type)
        {
            if (constantNames.TryGetValue(type, out string existing))
            {
                return existing;
            }
            string name = CleanExtension(type);
            if (IsKeyword(name) || numbers.Contains(name.First()))
            {
                name = "_" + name;
            }
            string unique = name;
            for (int i = 2; usedNames.Contains(unique); i++)
            {
                unique = name + "_" + i;
            }
            usedNames.Add(unique);
            constantNames.Add(type, unique);
            return unique;
        }

        private static bool IsKeyword(string name)
        {
            //this is not a comprehensive list, we just add to it as needed
            switch (name)
            {
                case "as":
                case "class":
                case "def":
                case "for":
                case "in":
                case "is":
                case "not":
                    return true;
            }
            return false;
        }

        static readonly Regex cleanregex = new Regex(@"[^a-z0-9_]");
        protected static string CleanExtension(string ext)
        {
            return cleanregex.Replace(ext.ToLowerInvariant().Replace('+', '_').Trim(), "");
        }

        protected static string quote(string value, char c = '"')
        {
            return string.Format($"{c}{{0}}{c}", value);
        }
    }
}
