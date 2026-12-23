import os
from datetime import datetime

AUTHOR = 'Nicolae CHEDEA'
SITENAME = 'Nicu CHEDEA'
SITETITLE = 'Nicu CHEDEA'
SITESUBTITLE = 'Software QA Manager'
SITEDESCRIPTION = (
    'Nicu Chedea is a Software QA Manager in Timișoara: a problem solver in '
    'software quality, test automation and CI infrastructure.'
)
SITEURL = ""
SITELOGO = SITEURL + "/images/nicu.jpg"

PATH = "content"

TIMEZONE = 'Europe/Bucharest'

DEFAULT_LANG = 'en'

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Links
LINKS = (
    ("CV (PDF)", "/pdf/Profile.pdf"),
    # The automated tests of this site and their latest results (repository: nicolae-chedea/testing).
    ("Testing", "https://testing.chedea.eu/"),
)

# Social widget
SOCIAL = (
    ("linkedin", "https://www.linkedin.com/in/nicu-chedea/"),
    ("github", "https://github.com/nicolae-chedea"),
    ("envelope", "mailto:nicu@chedea.eu"),
)

DEFAULT_PAGINATION = False

# Uncomment following line if you want document-relative URLs when developing
# RELATIVE_URLS = True

PAGE_ORDER_BY = 'reversed-basename'

STATIC_PATHS = ['images', 'fonts', 'extra/CNAME', 'extra/favicon.ico', 'extra/custom.css', 'pdf']
EXTRA_PATH_METADATA = {
    'extra/CNAME': {'path': 'CNAME'},
    'extra/favicon.ico': {'path': 'favicon.ico'},
    'extra/custom.css': {'path': 'static/custom.css'},
    }
CUSTOM_CSS = 'static/custom.css'

THEME = "theme"
# Templates in ./templates replace the theme's templates of the same name.
# (Absolute, because Pelican reads this path relative to where it is run from.)
THEME_TEMPLATES_OVERRIDES = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates")]
# Picture shown when a link to the site is shared (see templates/partial/og.html).
SOCIAL_CARD = "images/social-card.png"

GITHUB_CORNER_URL = "https://github.com/nicolae-chedea/nicolae-chedea.github.io"
THEME_COLOR_AUTO_DETECT_BROWSER_PREFERENCE = True
THEME_COLOR_ENABLE_USER_OVERRIDE = True

# Serve the theme's prebuilt CSS instead of compiling LESS in the visitor's browser.
USE_LESS = False
# The fonts are served from this site (content/fonts, loaded by custom.css), not from Google.
USE_GOOGLE_FONTS = False

# There are no blog posts, so don't publish the empty article index, archives,
# tags, categories and authors pages. Remove this line when the first post is written.
DIRECT_TEMPLATES = []

USE_FOLDER_AS_CATEGORY = False
MAIN_MENU = False
HOME_HIDE_TAGS = True

COPYRIGHT_YEAR = datetime.now().year
COPYRIGHT_NAME = "Nicu CHEDEA"

BROWSER_COLOR = "#0B370B"
PYGMENTS_STYLE = "monokai"