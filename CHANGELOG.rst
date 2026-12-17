Release notes
=============

Version 31.0.0
-----------------

 - Drop Python 3.10, support Python 3.15 and remove the pinned requirements
   files. Pin pluggy below 1.7, which plugincode does not support.
   https://github.com/aboutcode-org/typecode/pull/59
 - Replace binaryornot with an own binary detection, without chardet: text
   in UTF-16/32 with a BOM, CJK and single-byte encodings is detected as text.
   https://github.com/aboutcode-org/typecode/pull/62
 - Detect PDF files as binary from their signature.
   https://github.com/aboutcode-org/typecode/pull/64
 - Only parse PDF files in is_pdf_with_text: every file was parsed.
   https://github.com/aboutcode-org/typecode/pull/65
 - Skip the data and archive probes for directories and dangling symlinks,
   which crashed to_dict().
   https://github.com/aboutcode-org/typecode/pull/61
 - Treat a truncated PDF as a PDF without text instead of crashing, and
   report an error for an unreadable file instead of detecting it as text.
   https://github.com/aboutcode-org/typecode/pull/69
 - Strip the translations from the GNU message catalog (.mo) file type.
   https://github.com/aboutcode-org/typecode/pull/66
 - Add an is_macho attribute for Mach-O macOS and iOS binaries.
   https://github.com/aboutcode-org/typecode/pull/67
 - Recognize ``*.h.in`` template files as C source.
   https://github.com/aboutcode-org/typecode/pull/55
 - Guess the language of a file without extension only from strong hints:
   shebang, modeline, C and C++ includes.
   https://github.com/aboutcode-org/typecode/pull/68
 - Cache the lexer plugin entry points lookup.
   https://github.com/aboutcode-org/typecode/pull/57

Version 30.2.0
-----------------

 - Support linux/macos arm devices with system provided
   or installed libmagic
   https://github.com/aboutcode-org/typecode/pull/40

Version 30.1.0
-----------------

 - Support python3.14 and other misc fixes
   https://github.com/aboutcode-org/typecode/pull/46
 - Replace pkg_resources with importlib.metadata
   https://github.com/aboutcode-org/typecode/pull/45

Version 30.0.2
-----------------

 - Update link references of ownership from nexB to aboutcode-org

Version 30.0.1
-----------------

- Upgrade skeleton
- Fix ctypes import
- Bump dependencies


Version 30.0.0
-----------------

- Drop Calver
- Fix minor bugs
- Upgrade dependencies
- Adopt black style


Version 21.6.1
---------------

- Disable tracing that had been left enabled by mistake


Version 21.5.31
---------------

(yanked from PyPI)

- Update vendored pygments to 2.9.0
- Update commoncode to latest version
- Use new libmagic configuration based on a plugin, and environment variable
  or the system path.
- Only do content-based detection for programing language if there is no extension.
- Remove Actionscript3 from programing language detection. This is not common
  enough and is the source of too many false positives.


Version 21.2.24
---------------

- Update typecode-libmagic in particular on macOS for v11/Big Sur support


Version 21.1.21
---------------

- Update typecode-libmagic
- Drop using the standard library mimetypes modules because of
  https://github.com/nexB/typecode/issues/14
- Fix testing issues and testing requirements
- Update documentation and comments
- Uupdate to use latest commoncode


Version 21.1.9.1
----------------

- Work around Python bug https://github.com/nexB/typecode/issues/14


Version 21.1.9
----------------

- Remove Python 2
- Switch to plain Apache license per https://github.com/nexB/scancode-toolkit/issues/2337
- Improve documentation
- Enable Ci on more OS/Python combos


Version 21.1.8.1
----------------

- Upgrade to latest boilerplate skeletton
- Improve detection of Windows executables


Version 20.10.20
----------------

- Roll back Pygments and vendor with vendy


Version 20.10
-------------

- Code for content-based lexers from Pygments has been updated from v 2.2.0 to v 2.7.1
- Create data driven filetype tests and update test expectations


Version 20.09
-------------

- Initial release.
