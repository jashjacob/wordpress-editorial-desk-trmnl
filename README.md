# WordPress Editorial Desk for TRMNL

A read-only TRMNL recipe for any publicly accessible WordPress site with the standard REST API enabled. Enter the site's HTTPS base URL, such as `https://techzei.com`. For a subdirectory installation include that directory. Do not include a query string or the `wp-json` path.

## Layout previews

Rendered by TRMNL using Techzei sample data. Headlines and counts change with the configured site.

### Full

![Full layout](docs/images/full.png)

### Half Horizontal

<img src="docs/images/half-horizontal.png" alt="Half Horizontal layout" width="560">

### Half Vertical

<img src="docs/images/half-vertical.png" alt="Half Vertical layout" width="280">

### Quadrant

<img src="docs/images/quadrant.png" alt="Quadrant layout" width="280">

## Preview release

Download `wordpress-editorial-desk.zip` from a GitHub prerelease. In TRMNL open Private Plugins, import the ZIP, enter the public WordPress URL, and save. Verify Polling is selected, the two URLs contain the site field, Serverless is Python, and refresh is hourly. Force Refresh and inspect Full, Half Horizontal, Half Vertical and Quadrant on OG and X in both orientations.

## Data and limits

The recipe reads published posts from `/wp-json/wp/v2/posts`. It displays up to eight recent titles and their dates, and counts posts across the last seven calendar dates in the TRMNL user’s UTC offset (UTC fallback). The activity request is limited to the most recent 100 published posts, so counts can be incomplete on very busy sites. WordPress local publication dates appear beside headlines. Counts use `date_gmt` shifted by the user’s UTC offset when supplied. The offset is fixed at refresh time.

No credentials, draft posts, scheduled posts, page views or private analytics are requested. Sites that block public REST requests, use a different API path, or require authentication are currently unsupported. The site URL and public responses are processed by TRMNL.

## Development

Edit the files in `plugin/`. Run `python3 scripts/build.py` to create the flat import ZIP. The Python transform reads the two polling responses from `IDX_0` and `IDX_1`. The four Liquid files are the screen layouts.

Techzei is the initial example site. This project is independent of Techzei, WordPress and TRMNL.
