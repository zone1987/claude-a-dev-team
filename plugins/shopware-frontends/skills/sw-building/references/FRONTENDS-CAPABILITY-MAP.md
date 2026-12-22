# Capability map: what exists, what is missing, what to build

Use this list for estimates and for the first plan of a headless shop. "Not found" means: no match in a text search of `vue-starter-template`, `cms-base-layer`, `composables` and `helpers` at the commit named under Source. Check again before you rely on it.

## Contents

- [Ready to use](#ready-to-use)
- [There, but check or extend it](#there-but-check-or-extend-it)
- [Not found in packages and starter](#not-found-in-packages-and-starter)
- [Store API: routes that save own code](#store-api-routes-that-save-own-code)
- [Store API: gaps that need a plugin](#store-api-gaps-that-need-a-plugin)
- [Hard limits of headless](#hard-limits-of-headless)
- [The companion plugin](#the-companion-plugin)

## Ready to use

| Area | Part |
|---|---|
| Typed client | `api-client`, types from your own instance with `api-gen` |
| Session, currency, language | `useSessionContext`, `useInternationalization` |
| Catalog | `useNavigation`, `useListing`, `useProductSearch`, `useProductSearchSuggest`, `useProductConfigurator`, `useProductReviews` |
| Cart and checkout | `useCart`, `useCartItem`, `useAddToCart`, `useCheckout`, `useOrderPayment`; success, paid and unpaid pages in the starter |
| Account | `useUser`, `useAddress`, `useCustomerOrders`, `useOrderDetails`, `useCustomerPassword`; recovery and double opt-in pages in the starter |
| Wishlist | `useWishlist`, local for guests, synchronised for customers |
| Shopping Experiences | sections, all standard blocks and elements, listing filters, forms, 3D viewer in `cms-base-layer` |
| Layout settings | CSS classes, sizing mode and device visibility through `getCmsLayoutConfiguration` |
| Route resolving | `useUrlResolver`, `useNavigationSearch` for SEO URLs |
| Cacheable reads | `useCacheableRead`: GET with compressed criteria from Shopware 6.7.6.0 |
| Agent tools | WebMCP tools and checkout handoff in the starter, both off by default |

## There, but check or extend it

- **Cache:** the starter keeps pages for 24 hours (`isr`) and has no invalidation after a change in the Administration.
- **Personal pages** (`/checkout`, `/account`, `/wishlist`) render in the browser only.
- **Structured data:** product only, without rating, breadcrumb, organisation or search.
- **YouTube:** the element uses the privacy domain, a consent layer in front of it is not part of it.
- **Languages:** the starter ships en-GB, pl-PL and de-DE as files. Editors cannot change these texts in the Administration.
- **Design:** the components are styled with UnoCSS and design tokens. A custom look means overriding components, not only tokens.
- **Accessibility:** the starter loads `@nuxt/a11y`. That is a development aid, no proof of WCAG conformity.

## Not found in packages and starter

Plan each of these as own work:

| Topic | Note |
|---|---|
| Consent management | groups come from `/store-api/cookie-groups`, dialog and storage are yours |
| Content Security Policy and other security headers | decide before the first component |
| `hreflang`, `robots.txt`, `llms.txt` | the sitemap is there |
| Settings of the Administration | `/store-api/shop-settings` is not read, so registration, cart and listing switches have no effect |
| Country rules in forms | `vatIdRequired`, `postalCodeRequired` and similar fields |
| Legal parts for Germany and the EU | withdrawal function, legal guarantee notice, GARAN label, essential characteristics at the last checkout step, GPSR data |
| Accessible HTML version of order documents | `documentA11yMediaFile` |
| Guest to customer conversion, reorder | routes exist in the core |
| Product documents | `/store-api/product/{productId}/documents` |
| Tracking | after consent only |
| Error reporting and health endpoint | needed for operation |

## Store API: routes that save own code

Check these before you write a plugin route (Shopware 6.7.17.1): `/shop-settings`, `/breadcrumb/{id}`, `/cookie-groups`, `/legal-guarantee-notice`, `/product/{productId}/garan-label`, `/product/{productId}/documents`, `/product/{productId}/find-variant`, `/product/purchase-limit`, `/revocation-request-form`, `/account/convert-guest`, `/checkout/cart/reorder/{orderId}`, `/checkout/draft`, `/document/download/{documentId}/{deepLinkCode}`, `/sales-channel-file/{fileName}` (for example `llms.txt`), `/sitemap`, `/script/{hook}` (app scripts).

`/store-api/snippet` delivers the texts of the snippet module. It is marked experimental until 6.8. The older example `snippets-middleware` reads snippets with Admin API credentials; prefer the Store API route or an own one.

## Store API: gaps that need a plugin

- No event tells the frontend that an entity changed. Core webhooks cover only hookable entities, not CMS pages, snippets or SEO URLs.
- Withdrawal requests trigger a mail, the core stores nothing.
- Cookie groups come without a revision and without a proof of consent.
- The core has no rate limit on the routes for changing e-mail and password.
- Company data, ids of legal pages and similar basic information are not part of `/shop-settings`.
- The manufacturer has no address and no responsible person for the GPSR, custom fields are the way.
- No focal point for media. A plugin can keep it in `media.config`.

## Hard limits of headless

- **Themes and storefront parts of plugins do not render.** Every plugin with a visible part needs an own component. Check the list of installed plugins before the estimate.
- **Payment:** redirect methods work through `/handle-payment` with finish and error URL. Embedded fields (cards, express buttons) need the SDK of the provider in your frontend. Test each method the shop wants to offer.
- **Preview:** the Administration opens the Twig storefront. A draft preview in the headless frontend is own work.
- **Admin preview of custom CMS elements** is a second implementation in the Administration that has to be kept in step.
- **Two deployments:** a Shopware update can change the schema. Generate types and run the checks before both go live.
- **The rate limiter sees the address of the frontend server** until trusted proxies are configured.

## The companion plugin

A small Shopware plugin belongs to every production shop. Keep it generic and put customer specific elements into a second one.

1. Cache invalidation: collect changed entities, send signed tags to the frontend, retry after failure.
2. Shop information that no core route returns.
3. Interface texts with a prefix for the frontend, editable in the snippet module.
4. Consent revision and proof.
5. Storage of withdrawal requests.
6. Rate limits where the core has none.

Load `shopware-core`, `shopware-framework` and `shopware-cms` for the work on it.

## Source

- Repository [shopware/frontends](https://github.com/shopware/frontends), commit `e3bc333` of 2026-12-21. npm versions of 2026-12-22: `api-client` 1.8.1, `api-gen` 1.6.1, `composables` 1.15.1, `helpers` 1.10.0, `cms-base-layer` 4.1.2, `nuxt-module` 1.7.0.
- Route list and gaps: source code of Shopware 6.7.17.1, compared with an own companion plugin. Commercial extensions were not checked.
