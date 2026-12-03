import os
from enum import Enum, unique, auto

#constants

def __getExt(fileName):
    if '.' in fileName: return os.path.splitext(fileName)[1].replace('.', '').lower()
    else: return fileName.lower()

"""
Methods for translating between mime-types and file extensions
"""
def getMimeType(fileName):
    """
    Returns the mime type for the given file name
    :param str fileName A file name, file extension or file path specification
    """
    extension = __getExt(fileName)
    #getMimeType body

def getMimeTypeFileExtensions(mimeType):
    """
    Returns a list of possible file extensions for the given mime type
    :param str mimeType A mime Type
    """
    #getMimeTypeFileExtensions body
    
    return []

def getFileCategory(fileName):
    """
    Returns a file category for the given file name
    :param str fileName A file name, file extension or file path specification
    """
    extension = __getExt(fileName)
    if extension in (_7z, "7zip", ace, air, alz, apk, appx, appxbundle, arc, arj, "asec", "bar", br, bz2, bz3, "bzip", cab, cpio, crx, cso, deb, "dlc", dmg, ear, "egg", flatpak, gz, "gzip", hqx, "inv", "ipa", iso, "isz", jar, lha, lz, lz4, lzh, lzma, msix, msixbundle, msu, "nbh", "nupkg", ova, pak, rar, rpm, sis, sisx, sit, "sitd", sitx, snap, sqfs, squashfs, srcrpm, swm, tar, targz, taz, tbz, tbz2, tgz, tlz, txz, tzst, udeb, "vsix", war, "webarchive", "whl", wim, xap, xpi, xz, z, zip, zipx, zoo, zst, "zstd"):
        return FileCategory.Archive

    if extension in (_3ga, aac, ac3, aif, aifc, aiff, amr, ape, "arf", asx, au, caf, cda, dff, dsf, dts, "dvf", flac, "gp4", "gp5", gsm, it, kar, "logic", m3u, m3u8, m4a, m4b, m4p, m4r, mid, midi, mka, mp2, mp3, mpc, mpga, oga, ogg, opus, "pcm", pls, ra, "rec", s3m, snd, "sng", spx, tak, tta, "uax", wav, weba, wma, wpl, wv, xm, "zab"):
        return FileCategory.Audio

    if extension in (_as, asm, asp, "aspx", "astro", awk, "bash", bat, bib, c, cbl, cc, "cfg", cjs, "clj", "cljs", cls, cmake, cob, coffee, conf, "cp", cpp, cppm, cs, csh, css, cts, cxx, dart, diff, dockerfile, dtd, "edn", el, "env", erl, ex, exs, f, f90, f95, fish, _for, "fs", "fsi", "fsx", go, "gql", gradle, gradlekts, "graphql", groovy, gvy, h, "hcl", hh, hjson, hpp, "hrl", hs, htm, html, hxx, "inc", ini, ipynb, ixx, jad, java, jl, js, json, json5, "jsonc", jsonld, "jsp", jsx, kt, "kts", latex, less, lhs, lib, lisp, ltx, lua, m, mak, "matlab", mjs, mk, ml, mli, nim, nix, o, pas, patch, perl, php, php3, php4, php5, "phtml", pl, "properties", "proto", ps1, "psd1", "psm1", pxd, py, pyi, pyx, r, rb, "rc", rs, rss, sass, sc, scala, scm, "scpt", scss, sed, sh, shtml, "sol", sql, src, sty, styl, sv, "svelte", svh, swift, tcl, tex, "tf", toml, ts, tsx, vb, vbs, vhd, vhdl, "vue", ws, wsdl, xaml, "xcodeproj", xht, xhtml, xml, xsd, xsl, xslt, yaml, yml, zig, "zsh"):
        return FileCategory.Code

    if extension in (abw, "aww", azw, azw3, "azw4", cb7, cba, cbr, cbt, cbz, chm, "cnt", "dbx", djv, djvu, doc, docbook, docm, docx, dot, dotm, dotx, eml, epub, fb2, fodt, hwp, hwpx, "iba", "ibooks", "ind", "indd", kwd, "lit", lwp, mht, mhtml, mobi, mpp, msg, odf, odt, one, ott, pages, pmd, "prn", "prproj", ps, pub, "pwi", rep, rtf, sdw, "shs", "snp", sxw, tpl, vsd, "wlmp", wpd, wps, wri, zabw):
        return FileCategory.Document

    if extension in (_3fr, ai, apng, arw, avif, avifs, bmp, cpt, cr2, cr3, crw, cur, dds, dib, dng, dpx, "dt2", emf, eps, erf, exr, gif, hdr, heic, heics, heif, heifs, icns, ico, "icon", iiq, j2k, jfif, jng, jp2, jpe, jpeg, jpf, jpg, jpm, jxl, kdc, kra, ktx, ktx2, mng, mrw, nef, nrw, ora, orf, pam, pbm, pct, pcx, pef, pgm, pic, pict, png, pnm, ppm, psb, psd, "psdx", qoi, raf, ras, raw, rgb, rw2, sgi, sr2, srf, srw, svg, svgz, tga, "thm", tif, tiff, wbmp, wdp, webp, wmf, x3f, xbm, xcf, xpm):
        return FileCategory.Image

    if extension in (oxps, pdf, xps):
        return FileCategory.PDF

    if extension in (fodp, key, "keynote", kpr, odp, otp, pot, potm, potx, ppam, pps, ppsm, ppsx, ppt, pptm, pptx, sdd, "shw", sldm, sldx, sti, sxi):
        return FileCategory.Presentation

    if extension in (_123, "et", fods, gnumeric, numbers, ods, ots, qpw, sdc, stc, sxc, wk1, wk3, wk4, wks, xlam, xls, xlsb, xlsm, xlsx, xlt, xltm, xltx, xlw):
        return FileCategory.Spreadsheet

    if extension in ("adoc", "alx", application, "asciidoc", ass, csv, "diz", "eng", ics, ifb, log, lrc, "lst", markdown, md, mkd, nfo, opml, org, "plist", reg, rst, srt, ssa, sub, "tbl", text, "textile", tsv, txt, vcard, vcf, vtt):
        return FileCategory.Text

    if extension in ("264", _3g2, _3gp, _3gp2, _3gpp, _3gpp2, asf, avi, bik, "dash", "dat", divx, dv, "dvr", f4v, flc, fli, flv, h263, h264, "h265", "hevc", "ivf", m1v, m2t, m2ts, m2v, m4v, mjpeg, mjpg, mk3d, mkv, mod, mov, mp4, mp4v, mpe, mpeg, mpg, "mswmm", mts, mxf, ogm, ogv, qt, rm, rmvb, swf, "tod", "tp", vob, webm, wm, wmv, "y4m"):
        return FileCategory.Video

    # Fallback for extensions not listed above: their mime type's family decides.
    mimeType = getMimeType(extension) or ""
    if mimeType.startswith("image/"): return FileCategory.Image
    if mimeType.startswith("audio/"): return FileCategory.Audio
    if mimeType.startswith("video/"): return FileCategory.Video
    return FileCategory.Binary

@unique
class FileCategory(Enum):
    """
    Any file that can be extracted into several files
    """
    Archive = auto()
    """
    Any file that can only contain an audio stream
    """
    Audio = auto()
    """
    Any file that is unclassified or does not have a text representation
    """
    Binary = auto()
    """
    Any file that contains instructions that are compilable or machine-readable
    """
    Code = auto()
    """
    Any file that is designed for conveying structured information between people
    """
    Document = auto()
    """
    Any file that can only contain a single image or series of images
    """
    Image = auto()
    """
    Any file that is considered a document archive format
    """
    PDF = auto()
    """
    Any file that is designed for electronic presentations consisting of a series of separate pages or slides
    """
    Presentation = auto()
    """
    Any file in which data is arranged in rows and columns and can be manipulated and used in calculations
    """
    Spreadsheet = auto()
    """
    Any file that is not classified under another category and is not binary
    """
    Text = auto()
    """
    Any file that is designed to be a container for a video stream
    """
    Video = auto()