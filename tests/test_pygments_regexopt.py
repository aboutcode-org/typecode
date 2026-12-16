#
# Copyright (c) nexB Inc. and others. All rights reserved.
# ScanCode is a trademark of nexB Inc.
# SPDX-License-Identifier: Apache-2.0
# See http://www.apache.org/licenses/LICENSE-2.0 for the license text.
# See https://github.com/nexB/typecode for support or download.
# See https://aboutcode.org for more information about nexB OSS projects.
#

import warnings
from unittest import TestCase

from typecode._vendor.pygments.regexopt import regex_opt


class TestPygmentsRegexopt(TestCase):
    def test_regex_opt_does_not_emit_deprecation_warnings(self):
        with warnings.catch_warnings():
            warnings.simplefilter("error")
            result = regex_opt(["foobar", "foobaz", "barfoo"])

        assert result == "(barfoo|fooba(?:[rz]))"
