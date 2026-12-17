#
# Copyright (c) nexB Inc. and others. All rights reserved.
# ScanCode is a trademark of nexB Inc.
# SPDX-License-Identifier: Apache-2.0
# See http://www.apache.org/licenses/LICENSE-2.0 for the license text.
# See https://github.com/nexB/typecode for support or download.
# See https://aboutcode.org for more information about nexB OSS projects.
#

from unittest import TestCase
from unittest import mock

import pytest

from typecode._vendor.pygments.plugin import iter_entry_points
from typecode.pygments_lexers import ClassNotFound
from typecode.pygments_lexers import find_lexer_class_for_filename
from typecode.pygments_lexers import guess_lexer


class TestPygmentsLexers(TestCase):
    def test_find_lexer_class_for_filename_reads_plugin_entry_points_once(self):
        iter_entry_points.cache_clear()
        self.addCleanup(iter_entry_points.cache_clear)

        with mock.patch("importlib.metadata.entry_points", return_value=[]) as entry_points:
            assert find_lexer_class_for_filename("foo.c").__name__ == "CLexer"
            assert find_lexer_class_for_filename("bar.py").__name__ == "PythonLexer"

        assert entry_points.call_count == 1

    def test_guess_lexer_from_a_shebang(self):
        assert guess_lexer("#!/bin/bash\necho hello\n").name == "Bash"

    def test_guess_lexer_from_an_include_line(self):
        # C and C++ headers without an extension, such as Qt or libc++ headers.
        assert guess_lexer('#include "qstring.h"\n').name == "C"
        assert guess_lexer("#include <vector>\n").name == "C++"

    def test_guess_lexer_ignores_weak_hints(self):
        # Verilog scores any text with "reg", Haxe any text starting with a
        # "key: value" line.
        for text in (
            "Use of regular expressions is permitted.\n",
            "Format: https://example.com\nUpstream-Name: foo\n",
        ):
            with pytest.raises(ClassNotFound):
                guess_lexer(text)
