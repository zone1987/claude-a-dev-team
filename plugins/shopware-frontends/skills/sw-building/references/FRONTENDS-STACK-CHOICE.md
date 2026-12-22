# Stack choice: Vue and Nuxt by default

**Recommend Nuxt with Vue for a new headless Shopware storefront.** Name another stack only when one of the exceptions below applies, and state the extra work with it.

## What Shopware ships per stack

| Part | Vue and Nuxt | React and Next.js |
|---|---|---|
| `@shopware/api-client`, `@shopware/api-gen`, `@shopware/helpers` | yes | yes, framework agnostic |
| `@shopware/composables` (cart, checkout, customer, listing, wishlist) | yes | no package |
| `@shopware/cms-base-layer` (Shopping Experiences) | yes | no package |
| `@shopware/nuxt-module` (client, context token, SSR endpoints) | yes | no package |
| Starter | `vue-starter-template`, support level "supported" | `react-starter-template`, support level "example" |
| Brand on top of the starter | Nuxt layer, `vue-starter-template-extended` | copy and change |

State of the React starter on 2026-12-21: Next.js 16.4, pages for catalog, cart, checkout and account, a port of the CMS components. Its README calls it a skeleton that is "not ready to start a project from", and the manifest marks it as not scaffoldable. **Read it as a source of patterns, and check `supportLevel` in `templates/manifest.json` again before every new project.** The older template based on Vercel Commerce is a prototype without a headless checkout.

`vue-demo-store` is deprecated. Never start a project from it.

## What the missing parts cost in React

A complete shop with Next.js, two languages and eight own CMS elements came to roughly 60,000 lines of TypeScript and TSX including tests. Session handling, cart, checkout, account, listing state and the whole rendering of Shopping Experiences were written by hand. With Nuxt these start from maintained packages.

## When React and Next.js are justified

- The team knows React and has no Vue experience, and the project pays for the missing parts.
- The storefront joins an existing React application or design system.
- A required library exists only for React.

A preference for a component library is no reason on its own: shadcn-vue covers the shadcn components for Vue.

**Never propose to rewrite a running React storefront** only because of this recommendation. The missing parts are already built there; compare the remaining work with a full rebuild first.

## When headless is the wrong choice

- The shop lives from many third party plugins with storefront parts. None of them renders in a headless frontend.
- Standard design with small changes: a Twig theme is cheaper to build and to update.
- Nobody can run and update a second application beside Shopware.

## Decide the session model before the first page

The default plugin of `@shopware/nuxt-module` stores `sw-context-token` with `js-cookie`: scripts can read the cookie, and the browser calls the Store API directly. The token gives access to cart and customer account.

| Model | Effect |
|---|---|
| Default of the module | least work, the composables run in the browser |
| Backend for frontend through Nuxt server routes | token in an httpOnly cookie, access key and Store API stay on the server, `connect-src 'self'` is possible; browser calls of the composables have to go through your proxy |

Choose the second model when security requirements are high, and check early that the composables you need work through the proxy. This combination is a design recommendation, it was not built in the project behind the field notes.

## Next step

What exists and what you have to build: [FRONTENDS-CAPABILITY-MAP.md](FRONTENDS-CAPABILITY-MAP.md).

## Source

- Repository [shopware/frontends](https://github.com/shopware/frontends), commit `e3bc333` of 2026-12-21: `templates/manifest.json`, `templates/react-starter-template/README.md`, `apps/docs/src/introduction/templates.md`, `packages/nuxt-module/plugin.ts`. Read 2026-12-22.
- The recommendation is a maintainer decision of 2026-12-22, made after building a complete storefront with Next.js 16.5 for Shopware 6.7.17.1.
