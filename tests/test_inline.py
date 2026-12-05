import unittest

from mdlite.inline import render


class InlineTests(unittest.TestCase):
    def test_bold_italic_code(self):
        self.assertEqual(render("**b** and *i* and `c`"),
                         "<strong>b</strong> and <em>i</em> and <code>c</code>")

    def test_code_is_not_formatted(self):
        self.assertEqual(render("`*x*`"), "<code>*x*</code>")

    def test_link_and_image(self):
        self.assertEqual(render("[a](http://x.io)"), '<a href="http://x.io">a</a>')
        self.assertEqual(render("![alt](p.png)"), '<img src="p.png" alt="alt">')

    def test_html_is_escaped(self):
        self.assertEqual(render("<script>"), "&lt;script&gt;")

    def test_javascript_links_blocked(self):
        self.assertIn('href="#"', render("[x](javascript:alert(1))"))

    def test_snake_case_not_italic(self):
        self.assertEqual(render("my_var_name"), "my_var_name")


if __name__ == "__main__":
    unittest.main()
