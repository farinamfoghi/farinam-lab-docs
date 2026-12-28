"""Mark Persian articles and their code directions in the generated HTML."""
import re

def on_post_page(output, page, config):
    if not page.file.src_uri.endswith(".fa.md"):
        return output
    output, count = re.subn(
        r'(<article\b[^>]*\bclass="[^"]*\bmd-content__inner\b[^"]*"[^>]*)(>)',
        r'\1 lang="fa" dir="rtl"\2', output, count=1,
    )
    if count != 1:
        raise RuntimeError(f"No Material article found for {page.file.src_uri}")
    return re.sub(r'<(pre|code)(?=[\s>])([^>]*?)>', r'<\1\2 dir="ltr">', output)
