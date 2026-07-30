using FTT.generators;
using System;
using System.Threading.Tasks;

namespace FTT
{
    class Program
    {
        static async Task Main(string[] args)
        {
            try
            {
                await Sources.Parse(
                    typeof(CsharpGenerator),
                    typeof(PythonGenerator),
                    typeof(JavascriptGenerator)
                    );
            }
            catch (Exception e)
            {
                // ToString() so inner exceptions come through - the outer message on a
                // serialization failure is usually just "error in XML document (0, 0)".
                Console.WriteLine(e);
                Environment.ExitCode = 1;
            }
        }
    }
}
