# Rust Wipe Finder

A responsive Russian-language Rust server finder hosted with GitHub Pages.

## Features
- Search server names
- Filter by Vanilla/Modded
- Minimum online player filter
- Wipe-age filter when the source provides a wipe timestamp
- Favorites saved in browser local storage
- Manual refresh and five-minute refresh while the page is open

## Data source
The app requests the public Rustly server catalogue API:
`https://rustly.com/api/v1/servers/`

The app only displays fields supplied by the API. Wipe age is shown as unavailable if no recognized wipe timestamp is present. Vanilla/Modded is a best-effort classification from the API fields and server name; verify important server details on the server's own page.

## Publish with GitHub Pages
1. Open repository **Settings → Pages**.
2. Under **Build and deployment**, choose **GitHub Actions** as the source.
3. Open **Actions** and wait for **Deploy Rust Wipe Finder** to finish.
4. The site will be available at `https://monkidluffi22-lang.github.io/rust-wipe-finder/`.

## Limitations
- Automatic refresh runs only while the page is open.
- Browser access to the API depends on the API allowing cross-origin requests (CORS).
- Push notifications and background monitoring are not included in this static version.
