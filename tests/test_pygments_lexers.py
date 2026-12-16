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

from typecode._vendor.pygments.plugin import iter_entry_points
from typecode.pygments_lexers import find_lexer_class_for_filename


class TestPygmentsLexers(TestCase):
    def test_find_lexer_class_for_filename_reads_plugin_entry_points_once(self):
        iter_entry_points.cache_clear()
        self.addCleanup(iter_entry_points.cache_clear)

        with mock.patch("importlib.metadata.entry_points", return_value=[]) as entry_points:
            assert find_lexer_class_for_filename("foo.c").__name__ == "CLexer"
            assert find_lexer_class_for_filename("bar.py").__name__ == "PythonLexer"

        assert entry_points.call_count == 1
