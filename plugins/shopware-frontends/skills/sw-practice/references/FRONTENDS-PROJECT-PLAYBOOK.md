# Playbook: planning and building a headless shop

Order, decisions, checks and Claude plugins for a new project. The facts behind it are in [FRONTENDS-FIELD-NOTES.md](FRONTENDS-FIELD-NOTES.md).

## Contents

- [Questions before the estimate](#questions-before-the-estimate)
- [Order of work](#order-of-work)
- [Recommendations](#recommendations)
- [Definition of done](#definition-of-done)
- [Claude plugins and skills](#claude-plugins-and-skills)

## Questions before the estimate

1. Which installed plugins have a visible part in the storefront? Each one is own work.
2. Which payment methods, and does each one work with a redirect?
3. Which languages, currencies and domains? One domain per language or path prefixes?
4. Business customers, customer group prices, net display?
5. Which country's law applies, and who delivers the legal texts?
6. Who edits content, and which own CMS elements do they need?
7. Where does the frontend run, and can it reach Shopware during the build?
8. Is the Twig storefront enough? See "When headless is the wrong choice" in FRONTENDS-STACK-CHOICE (skill `sw-building`).

## Order of work

1. **Foundation:** local environment, `vue-starter-template`, generated types, sales channel with domains, checks in the pipeline.
2. **Session model, security headers, error reporting.** Changing these later touches every page.
3. **Matrix of settings:** list the settings of the Administration, mark which take effect.
4. **Routing and SEO:** SEO URLs, real 301 and 404 answers, canonical, `hreflang`, sitemap.
5. **Shopping Experiences** with the standard elements, then the own ones, each with block and Administration preview.
6. **Cache with invalidation** through the companion plugin. Build it before the catalog grows.
7. **Catalog:** listing, filters, search, product page with variants.
8. **Cart, checkout, order, payment.**
9. **Account,** documents, guest orders.
10. **Law and consent,** then tracking.
11. **Operation:** container, health and readiness endpoint, warm up, logs.
12. **Measurement** on the production build, manual accessibility checks, review.

Accessibility, translation and tests belong to every step, not to the end.

## Recommendations

- **Extend the starter through a Nuxt layer** and override single components. Copying it cuts off updates.
- **Use the core before own code.** Read the route list of the installed version first.
- **Keep project design apart** from generic code (tokens, logos, overrides in one folder). The next shop starts from the generic part.
- **Colour variants need own pictures.** Without them a colour filter shows products that visibly have another colour. Check the picture of every active variant during the import.
- **Timeouts:** give placing an order more time than reads (60 seconds worked) and set the proxy timeout above it. Never send an order a second time by itself after a timeout.
- **Test data:** mark it, keep orders on a payment method without a provider, remove it afterwards.
- **Pin versions** of the `@shopware/*` packages and read the changelogs, they change often.
- **Generate types from the own instance,** plugin routes are missing in the default types.

## Definition of done

- Works at 320 px, tablet and desktop, with keyboard only and at 400 % zoom.
- Every visible text comes from Shopware in every language.
- Every related setting of the Administration was switched, and the storefront showed it exactly as set. No setting is left without effect.
- A change in the Administration appears without a deployment.
- Loading, empty, error and maintenance state exist.
- No violation of the Content Security Policy in the console.
- Lint, types and tests are green, the page stays within its budget on a production build.

## Claude plugins and skills

Enable only what the project uses: every plugin costs space in the skill listing.

| Purpose | Plugin | Marketplace |
|---|---|---|
| Packages and storefront | `shopware-frontends` | `claude-a-dev-team` |
| Store API, routes, cart, CMS elements | `shopware-api`, `shopware-framework`, `shopware-checkout`, `shopware-cms` | `claude-a-dev-team` |
| Companion plugin | `shopware-core`, `shopware-data`, `shopware-quality`, `shopware-testing` | `claude-a-dev-team` |
| Vue | `vue-best-practices`, `vue-router-best-practices`, `vue-testing-best-practices` | `vuejs-ai/skills` |
| Components for Vue | `shadcn-vue` | `claude-a-dev-team` |
| React, only for that stack | `nextjs`, `react-best-practices`, `react-hook-form-zod` | `secondsky/claude-skills` |
| Components for React | `shadcn` | `claude-a-dev-team` |
| Interaction and motion | `emil` | `emilkowalski/skills` |
| Review of the interface | `design-review` | `secondsky/claude-skills` |
| Headers and XSS | `security-headers-configuration`, `xss-prevention` | `secondsky/claude-skills` |
| Browser tests | `playwright` | `claude-a-dev-team` |
| Speed and accessibility in the browser | `chrome-devtools-mcp` | `claude-plugins-official` |
| Screenshots and Lighthouse in DDEV | `ddev-browserless` | `avhulst/ddev-browserless` |
| Plans and work with agents | `superpowers` | `claude-plugins-official` |
| Keeping code small | `ponytail` | `DietrichGebert/ponytail` |

A documentation server such as Context7 helps with Nuxt, Next.js and Tailwind, their APIs change faster than the knowledge of a model.

**Own review agent:** define a reviewer with read access only and fresh context. It gets the task and the acceptance criteria, never the author's opinion.

## Source

Own project notes of 2026-12-21 to 2026-12-22 (Shopware 6.7.17.1). The order for Nuxt is a recommendation derived from a Next.js project, it was not run through with Nuxt. The plugins were installed on 2026-12-22, not all of them were used in depth.
