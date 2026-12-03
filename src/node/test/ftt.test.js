import { describe, it } from 'node:test'
import assert from 'node:assert/strict'
import { FTT, FileCategory } from '../dist/FTT.js'

describe('getMimeType', () => {
  it('returns the mime type for a known extension', () => {
    assert.equal(FTT.getMimeType('example.txt'), 'text/plain')
    assert.equal(FTT.getMimeType('example.jpg'), 'image/jpeg')
    assert.equal(FTT.getMimeType('example.mp3'), 'audio/mpeg')
    assert.equal(FTT.getMimeType('example.zip'), 'application/zip')
    assert.equal(FTT.getMimeType('example.pdf'), 'application/pdf')
    assert.equal(
      FTT.getMimeType('example.docx'),
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
    )
  })

  it('accepts a full path', () => {
    assert.equal(FTT.getMimeType('Path/To/My/File.doc'), 'application/msword')
  })

  it('prefers the primary type over upstream fallbacks and overrides', () => {
    assert.equal(FTT.getMimeType('example.cpio'), 'application/x-cpio')
    assert.equal(FTT.getMimeType('example.md'), 'text/markdown')
    assert.equal(FTT.getMimeType('example.ts'), 'application/typescript')
  })

  it('uses the last extension of the file name', () => {
    assert.equal(FTT.getMimeType('archive.tar.gz'), 'application/gzip')
    assert.equal(FTT.getMimeType('My.Folder/notes.txt'), 'text/plain')
    assert.equal(FTT.getMimeType('My.Folder\\notes.txt'), 'text/plain')
    assert.equal(FTT.getFileCategory('archive.tar.gz'), FileCategory.Archive)
  })

  it('accepts a bare extension with no file name', () => {
    assert.equal(FTT.getMimeType('txt'), 'text/plain')
  })

  it('is case-insensitive', () => {
    assert.equal(FTT.getMimeType('EXAMPLE.TXT'), 'text/plain')
  })

  it('returns undefined for an unknown extension', () => {
    assert.equal(FTT.getMimeType('example.unknown'), undefined)
  })
})

describe('getMimeTypeFileExtensions', () => {
  it('returns the extensions for a known mime type', () => {
    assert.deepEqual(FTT.getMimeTypeFileExtensions('text/csv'), ['csv'])
  })

  it('lists the preferred extension first', () => {
    assert.equal(FTT.getMimeTypeFileExtensions('text/plain')[0], 'txt')
    assert.equal(FTT.getMimeTypeFileExtensions('image/jpeg')[0], 'jpg')
  })

  it('returns an empty array for an unknown mime type', () => {
    assert.deepEqual(FTT.getMimeTypeFileExtensions('invalid/mime'), [])
  })
})

describe('getFileCategory', () => {
  it('categorises known extensions', () => {
    assert.equal(FTT.getFileCategory('example.zip'), FileCategory.Archive)
    assert.equal(FTT.getFileCategory('example.mp3'), FileCategory.Audio)
    assert.equal(FTT.getFileCategory('example.js'), FileCategory.Code)
    assert.equal(FTT.getFileCategory('example.docx'), FileCategory.Document)
    assert.equal(FTT.getFileCategory('example.jpg'), FileCategory.Image)
    assert.equal(FTT.getFileCategory('example.pdf'), FileCategory.PDF)
    assert.equal(FTT.getFileCategory('example.pptx'), FileCategory.Presentation)
    assert.equal(FTT.getFileCategory('example.xlsx'), FileCategory.Spreadsheet)
    assert.equal(FTT.getFileCategory('example.txt'), FileCategory.Text)
  })

  it('falls back to Binary for an unknown extension', () => {
    assert.equal(FTT.getFileCategory('example.unknown'), FileCategory.Binary)
  })
})

describe('FileCategory', () => {
  it('exposes every documented category', () => {
    assert.deepEqual(Object.keys(FileCategory), [
      'Archive', 'Audio', 'Binary', 'Code', 'Document',
      'Image', 'PDF', 'Presentation', 'Spreadsheet', 'Text', 'Video',
    ])
  })
})
