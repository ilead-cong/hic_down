# Sphinx configuration for the hic_down documentation site.
from datetime import datetime

project = "hic_down"
author = "hic_down contributors"
copyright = f"{datetime.now():%Y}, hic_down contributors"

# Keep in sync with bin/help_write.py::version()
version = "0.0.1"
release = version

extensions = [
    "myst_parser",
]

source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}

# superpowers/* holds process docs (specs/plans) and must stay out of the site.
exclude_patterns = ["_build", "superpowers/*", "Thumbs.db", ".DS_Store"]

language = "en"

html_theme = "sphinx_rtd_theme"
html_static_path = ["_static"]
