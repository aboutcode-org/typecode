#
# Copyright (c) nexB Inc. and others. All rights reserved.
# ScanCode is a trademark of nexB Inc.
# SPDX-License-Identifier: Apache-2.0
# See http://www.apache.org/licenses/LICENSE-2.0 for the license text.
# See https://github.com/aboutcode-org/typecode for support or download.
# See https://aboutcode.org for more information about nexB OSS projects.
#

import os

import pytest

from commoncode.testcase import FileBasedTesting

from typecode.binary import get_starting_chunk
from typecode.binary import is_binary_chunk


class TestBinary(FileBasedTesting):
    test_data_dir = os.path.join(os.path.dirname(__file__), "data")

    def test_is_binary_chunk_on_text(self):
        assert not is_binary_chunk(b"")
        assert not is_binary_chunk(b"int main(void) { return 0; }\n")
        assert not is_binary_chunk("caf\xe9 na\xefve 中文\n".encode("utf-8"))
        # Terminal colors and the man page bold made of backspaces.
        assert not is_binary_chunk(b"\x1b[1mred\x1b[0m N\bNA\bAM\bME\f\n")

    def test_is_binary_chunk_on_single_byte_encoded_text(self):
        russian = "Я помню чудное мгновенье: передо мной явилась ты.\n" * 30
        french = "Un élève a créé ce fichier à Noël, ÿ compris.\n" * 30
        assert not is_binary_chunk(russian.encode("cp1251")[:1024])
        assert not is_binary_chunk(russian.encode("koi8-r")[:1024])
        assert not is_binary_chunk(french.encode("latin-1")[:1024])
        csv = "Dupont;Hélène;Crédit Agricole;Orléans;45000\n" * 40
        assert not is_binary_chunk(csv.encode("cp1252")[:1024])

    def test_is_binary_chunk_on_cjk_text(self):
        chinese = "中华人民共和国是社会主义国家。\n" * 100
        japanese = "日本国民は正当に選挙された国会を通じて行動する。\n" * 100
        korean = "대한민국은민주공화국이다。\n" * 100
        kana = "にほんごのぶんしょうはひらがなとかたかなでかけます。\n" * 100
        # A chunk cut in the middle of a character is still text.
        assert not is_binary_chunk(chinese.encode("utf-8")[:1024])
        assert not is_binary_chunk(chinese.encode("gb2312")[:1023])
        assert not is_binary_chunk(japanese.encode("utf-8")[:1024])
        assert not is_binary_chunk(japanese.encode("euc-jp")[:1023])
        assert not is_binary_chunk(korean.encode("utf-8")[:1024])
        assert not is_binary_chunk(korean.encode("euc-kr")[:1023])
        assert not is_binary_chunk(kana.encode("shift_jis")[:1023])

    def test_is_binary_chunk_on_binary(self):
        assert is_binary_chunk(b"\x7fELF\x01\x01\x01\x00\x00\x00")
        assert is_binary_chunk(b"some text\x00with a null byte")
        assert is_binary_chunk(bytes(range(1, 9)) * 100)
        # UTF-16 text without a byte order mark is not detected as text.
        assert is_binary_chunk("Copyright\n".encode("utf-16-le"))

    def test_is_binary_chunk_control_ratio_threshold(self):
        # Text has at most 2% of control bytes, binaries without a NUL byte at least 7%.
        assert not is_binary_chunk((b"x" * 49 + b"\x01") * 20)
        assert is_binary_chunk((b"x" * 13 + b"\x01") * 70)

    def test_is_binary_chunk_whitespace_ratio_threshold(self):
        # Without control bytes, and not decodable as multibyte text.
        high_bytes = bytes(range(0x80, 0xFE))
        # A CSV file with only line ends has about 2% of whitespace, pixel data none.
        assert not is_binary_chunk((high_bytes[:49] + b"\n") * 20)
        assert is_binary_chunk(high_bytes * 8)

    def test_is_binary_chunk_on_binary_files_without_a_nul_byte(self):
        for name in (
            "filetest/media/Image.pgm",
            "filetest/binary/pixelstream.rgb",
            "filetest/binary-random/binary_random_1",
        ):
            chunk = get_starting_chunk(self.get_test_loc(name))
            assert b"\x00" not in chunk
            assert is_binary_chunk(chunk), name

    def test_is_binary_chunk_on_utf16_and_utf32_text(self):
        text = "Copyright (c) caf\xe9\n"
        assert not is_binary_chunk(text.encode("utf-16"))
        assert not is_binary_chunk(text.encode("utf-32"))
        # A chunk cut in the middle of a character is still text.
        assert not is_binary_chunk(text.encode("utf-16")[:-1])

    def test_is_binary_chunk_on_invalid_utf16_after_a_bom(self):
        # A lone high surrogate is not valid UTF-16.
        assert is_binary_chunk(b"\xff\xfe\x00\xd8A\x00")

    def test_get_starting_chunk(self):
        test_file = self.get_test_loc("contenttype/code/c/c_code.c")
        with open(test_file, "rb") as f:
            assert get_starting_chunk(test_file) == f.read(1024)

    def test_get_starting_chunk_raises_on_a_missing_file(self):
        # An unreadable file is not text: the error is for the caller to report.
        with pytest.raises(FileNotFoundError):
            get_starting_chunk(self.get_temp_file())
