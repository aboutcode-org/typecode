#
# Copyright (c) nexB Inc. and others. All rights reserved.
# ScanCode is a trademark of nexB Inc.
# SPDX-License-Identifier: Apache-2.0
# See http://www.apache.org/licenses/LICENSE-2.0 for the license text.
# See https://github.com/aboutcode-org/typecode for support or download.
# See https://aboutcode.org for more information about nexB OSS projects.
#

"""
Detect if a file is binary or text from the bytes at its start.
"""

import codecs

# The two ratios below were measured on about 28,000 files: source code, packages,
# Python libraries and Linux system files.

# Text has no control bytes, except whitespace, backspace (bold in man pages)
# and escape (terminal colors).
CONTROL_BYTES = bytes(range(1, 8)) + bytes(range(14, 27)) + bytes(range(28, 32)) + b"\x7f"
# Text has at most 2% of control bytes, binaries without a NUL byte at least 7%,
# and random bytes about 10%.
MAX_CONTROL_RATIO = 0.05

# Text in a single-byte encoding, such as Latin-1 or Windows-1251, has some ASCII
# whitespace, at least its line ends.
ASCII_WHITESPACE = b" \t\n\v\f\r"
# Pixel data has no whitespace, and a CSV file with only line ends about 2%.
MIN_WHITESPACE_RATIO = 0.01

# UTF-32 first: its little endian BOM starts with the UTF-16 one.
UNICODE_BOMS = (
    (codecs.BOM_UTF32_LE, "utf-32"),
    (codecs.BOM_UTF32_BE, "utf-32"),
    (codecs.BOM_UTF16_LE, "utf-16"),
    (codecs.BOM_UTF16_BE, "utf-16"),
)

# Encodings of text made mostly of non-ASCII bytes, such as Chinese or Korean.
# GB18030 is left out: it decodes most binary data.
MULTIBYTE_TEXT_ENCODINGS = ("utf-8", "gbk", "big5", "shift_jis", "euc-jp", "euc-kr")


def get_starting_chunk(location):
    """
    Return the first 1024 bytes of the file at `location`, or empty bytes if the
    file cannot be read.
    """
    try:
        with open(location, "rb") as f:
            return f.read(1024)
    except OSError:
        return b""


def is_binary_chunk(chunk):
    """
    Return True if the `chunk` bytes, read from the start of a file, are likely
    from a binary file.
    """
    if not chunk:
        return False

    bom_encoding = get_bom_encoding(chunk)
    if bom_encoding:
        return not can_decode(chunk, bom_encoding)

    if b"\x00" in chunk:
        return True

    chunk_length = len(chunk)
    control_count = chunk_length - len(chunk.translate(None, CONTROL_BYTES))
    if control_count / chunk_length > MAX_CONTROL_RATIO:
        return True

    if chunk.isascii() or is_multibyte_text(chunk):
        return False

    whitespace_count = chunk_length - len(chunk.translate(None, ASCII_WHITESPACE))
    return whitespace_count / chunk_length < MIN_WHITESPACE_RATIO


def get_bom_encoding(chunk):
    """
    Return the UTF-16 or UTF-32 encoding named by the byte order mark at the start
    of the `chunk` bytes, or an empty string.
    """
    for bom, encoding in UNICODE_BOMS:
        if chunk.startswith(bom):
            return encoding
    return ""


def is_multibyte_text(chunk):
    """
    Return True if the `chunk` bytes decode with a multibyte text encoding.
    """
    return any(can_decode(chunk, encoding) for encoding in MULTIBYTE_TEXT_ENCODINGS)


def can_decode(chunk, encoding):
    """
    Return True if the `chunk` bytes decode with `encoding`.
    """
    # An incremental decoder accepts a chunk ending in the middle of a character.
    decoder = codecs.getincrementaldecoder(encoding)()
    try:
        decoder.decode(chunk)
    except UnicodeDecodeError:
        return False
    return True
