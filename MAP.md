# Map: where stretch-storybook behaviour lives

Behaviour or business term → where it lives → what to know before changing it.
Navigation, not fact: if a file disagrees, the file wins. Update this map in the same PR that moves the code.
Storybook scaffold on Create React App, started in November 2023 for shared Stretch UI components and never filled in: three commits, no stories committed. Entry `src/index.js`.

## Layout
| Behaviour / term | Lives in | Note |
|---|---|---|
| Storybook config | `.storybook/main.js`, `.storybook/preview.js` | Picks up `src/**/*.stories.*` and `*.mdx`; none exist yet |
| App shell | `src/App.js`, `public/` | CRA boilerplate |
| Scripts | `package.json` | `npm run storybook` (port 6006), `npm run build-storybook` |
| Tests | `src/App.test.js` | CRA placeholder only |
| Deploy | none | No workflow or host config; nothing ships on merge |
| Map check | `scripts/map_check.py`, `.github/workflows/map-check.yml` | CI on every PR |

## Not in this repo
- Real components: stretch-admin (live admin UI); the design systems in investor-portal and merchant-portal.
