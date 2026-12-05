import unittest

from mdlite import convert


class ParserTests(unittest.TestCase):
    def test_headings(self):
        self.assertEqual(convert("# Hi\n## There"), "<h1>Hi</h1>\n<h2>There</h2>")

    def test_paragraph_joins_lines(self):
        self.assertEqual(convert("a\nb\n\nc"), "<p>a b</p>\n<p>c</p>")

    def test_lists(self):
        self.assertEqual(convert("- a\n- b"), "<ul><li>a</li><li>b</li></ul>")
        self.assertEqual(convert("1. a\n2. b"), "<ol><li>a</li><li>b</li></ol>")

    def test_blockquote_nested_markdown(self):
        self.assertEqual(convert("> **hi**"), "<blockquote><p><strong>hi</strong></p></blockquote>")

    def test_fenced_code_escapes_html(self):
        out = convert("```py\nprint('<x>')\n```")
        self.assertEqual(out, "<pre><code class=\"language-py\">print('&lt;x&gt;')</code></pre>")

    def test_rule(self):
        self.assertEqual(convert("---"), "<hr>")

    def test_paragraph_stops_at_list(self):
        self.assertEqual(convert("text\n- item"), "<p>text</p>\n<ul><li>item</li></ul>")

    def test_empty(self):
        self.assertEqual(convert(""), "")


if __name__ == "__main__":
    unittest.main()
