"""A14 fixtures: lyric files with known text. Run: python3 mkfix_lyrics.py [outdir]   (default ./lyrics)
Builds .txt in several encodings, .docx from python-docx and from LibreOffice, a .docx with a text box
(and its VML fallback, which must not be read twice), a stored (uncompressed) .docx, and bad files."""
import sys, os, json, zipfile, shutil, subprocess, tempfile
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lyrics')
os.makedirs(OUT, exist_ok=True)
truth = {}
SONG = ("[Verse 1]\n"
        "Dashboard glow and a two‑lane prayer\n"
        "“Hold on,” she said — café lights in the rear\n"
        "\tTabbed line stays put\n"
        "\n"
        "[Chorus: gang vocals]\n"
        "Rust on the radio, rust on the radio 🎶\n"
        "(ooh, ooh)\n"
        "\n"
        "[Bridge]\n"
        "Naïve little town, señor, über‑late")
def w(name, data): open(os.path.join(OUT, name), 'wb').write(data)
# .txt in many encodings (CRLF on purpose; Forge normalizes to \n)
crlf = SONG.replace('\n', '\r\n')
w('utf8.txt', crlf.encode('utf-8')); truth['utf8.txt'] = SONG
w('utf8-bom.txt', b'\xef\xbb\xbf' + SONG.encode('utf-8')); truth['utf8-bom.txt'] = SONG
w('utf16le.txt', b'\xff\xfe' + crlf.encode('utf-16-le')); truth['utf16le.txt'] = SONG
w('utf16be.txt', b'\xfe\xff' + SONG.encode('utf-16-be')); truth['utf16be.txt'] = SONG
w('utf16le-nobom.txt', crlf.encode('utf-16-le')); truth['utf16le-nobom.txt'] = SONG
CP = "[Verse]\n“Smoke on the water,” café au lait\nfiancée — naïve\n\n[Chorus]\nhey"
w('cp1252.txt', CP.replace('\n', '\r\n').encode('cp1252')); truth['cp1252.txt'] = CP
w('trailing.txt', ("\n\n" + SONG + "\n\n   \n").encode('utf-8')); truth['trailing.txt'] = "\n\n" + SONG
w('second.txt', b"[Verse 2]\nSecond file line one\nSecond file line two"); truth['second.txt'] = "[Verse 2]\nSecond file line one\nSecond file line two"
w('third.txt', b"Third import, no tags"); truth['third.txt'] = "Third import, no tags"
# .docx via python-docx: paragraphs, a soft line break, a tab, empty paragraphs, a table, a deleted-tracked run is not added
from docx import Document
d = Document()
d.add_paragraph('[Intro]')
p = d.add_paragraph('First line'); r = p.add_run(); r.add_break(); p.add_run('same paragraph, after a break')
p = d.add_paragraph(); p.add_run('Tab'); p.add_run().add_tab(); p.add_run('after tab')
d.add_paragraph('')
d.add_paragraph('[Chorus]')
d.add_paragraph('“Curly” quotes — and émoji 🎸')
t = d.add_table(rows=1, cols=2); t.cell(0, 0).text = 'cell A'; t.cell(0, 1).text = 'cell B'
d.add_paragraph('[Outro]')
fp = os.path.join(OUT, 'pydocx.docx'); d.save(fp)
truth['pydocx.docx'] = '[Intro]\nFirst line\nsame paragraph, after a break\nTab\tafter tab\n\n[Chorus]\n“Curly” quotes — and émoji 🎸\ncell A\ncell B\n[Outro]'
# text box (DrawingML) + its VML fallback copy → must come in once
TB = ('<w:p><w:r><w:t>Before box</w:t></w:r><w:r><mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006">'
      '<mc:Choice Requires="wps"><w:drawing><wp:anchor xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"><a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:graphicData uri="x">'
      '<wps:wsp xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape"><wps:txbx><w:txbxContent><w:p><w:r><w:t>Boxed line</w:t></w:r></w:p></w:txbxContent></wps:txbx></wps:wsp>'
      '</a:graphicData></a:graphic></wp:anchor></w:drawing></mc:Choice><mc:Fallback><w:pict><v:shape xmlns:v="urn:schemas-microsoft-com:vml"><v:textbox><w:txbxContent><w:p><w:r><w:t>Boxed line</w:t></w:r></w:p></w:txbxContent></v:textbox></v:shape></w:pict></mc:Fallback></mc:AlternateContent></w:r></w:p>'
      '<w:p><w:r><w:t xml:space="preserve">  spaced  </w:t></w:r><w:del><w:r><w:delText>DELETED</w:delText></w:r></w:del><w:r><w:instrText>PAGE</w:instrText></w:r></w:p>')
def rezip(src, dst, edit=None, stored=False):
    zin = zipfile.ZipFile(src); zout = zipfile.ZipFile(dst, 'w', zipfile.ZIP_STORED if stored else zipfile.ZIP_DEFLATED)
    for it in zin.infolist():
        data = zin.read(it.filename)
        if edit and it.filename == 'word/document.xml': data = edit(data.decode('utf-8')).encode('utf-8')
        zout.writestr(it.filename, data)
    zout.close()
d2 = Document(); d2.add_paragraph('[Verse]'); tmp = os.path.join(OUT, '_tmp.docx'); d2.save(tmp)
rezip(tmp, os.path.join(OUT, 'textbox.docx'), lambda x: x.replace('<w:sectPr', TB + '<w:sectPr', 1))
truth['textbox.docx'] = '[Verse]\nBefore box\nBoxed line\n  spaced'
rezip(fp, os.path.join(OUT, 'stored.docx'), stored=True); truth['stored.docx'] = truth['pydocx.docx']
os.remove(tmp)
# .docx written by LibreOffice Writer (a different producer)
with tempfile.TemporaryDirectory() as td:
    src = os.path.join(td, 'lowriter.txt'); open(src, 'w', encoding='utf-8').write(SONG.replace('\t', ''))
    subprocess.run(['soffice', '--headless', '--convert-to', 'docx:MS Word 2007 XML', '--outdir', td, src], check=True, capture_output=True, timeout=120)
    shutil.copy(os.path.join(td, 'lowriter.docx'), os.path.join(OUT, 'lowriter.docx'))
truth['lowriter.docx'] = SONG.replace('\t', '').replace('\u2011', '-')  # Writer stores U+2011 as w:noBreakHyphen → '-'
# bad files → expected error code
bad = {}
w('empty.txt', b''); bad['empty.txt'] = 'empty'
w('spaces.txt', b'  \r\n\r\n\t '); bad['spaces.txt'] = 'empty'
w('binary.txt', b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR' + bytes(range(256)) * 4); bad['binary.txt'] = 'binary'
w('old.doc', b'\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1' + b'\x00' * 600); bad['old.doc'] = 'doc'
w('locked.docx', b'\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1' + b'\x00' * 600); bad['locked.docx'] = 'locked'
w('fake.docx', b'this is not a zip at all'); bad['fake.docx'] = 'docx'
zipfile.ZipFile(os.path.join(OUT, 'nodoc.docx'), 'w').writestr('hello.txt', 'hi'); bad['nodoc.docx'] = 'docx'
w('notes.pdf', b'%PDF-1.4\n%%EOF'); bad['notes.pdf'] = 'other'
w('big.txt', b'la ' * 400000); bad['big.txt'] = 'big'
json.dump({'good': truth, 'bad': bad}, open(os.path.join(OUT, 'truth.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'{len(truth)} good + {len(bad)} bad fixtures → {OUT}')
