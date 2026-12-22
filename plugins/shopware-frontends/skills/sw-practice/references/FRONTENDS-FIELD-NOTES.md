# Field notes from a complete headless storefront

Decisions and findings from building a full shop (catalog, checkout, account, Shopping Experiences) against Shopware 6.7.17.1. The shop runs on Next.js 16.5. Sections marked **Next.js** apply only there, everything else applies to Nuxt as well.

## Contents

- [Architecture decisions](#architecture-decisions)
- [Settings of the Administration](#settings-of-the-administration)
- [Shopping Experiences](#shopping-experiences)
- [Cache and invalidation](#cache-and-invalidation)
- [Store API behaviour](#store-api-behaviour)
- [Business customers](#business-customers)
- [Law and accessibility](#law-and-accessibility)
- [Security](#security)
- [Performance](#performance)
- [Next.js only](#nextjs-only)
- [Working with several agents](#working-with-several-agents)

## Architecture decisions

- **Backend for frontend.** The browser talks only to the frontend server. Access key and `sw-context-token` stay there, the token in an httpOnly `__Host-` cookie.
- **Everything visible is maintainable in the Administration:** content through Shopping Experiences, navigation and footer through categories, interface texts through snippets. The code holds fallback texts for an outage only.
- **Two Shopware plugins:** a generic one that every headless shop needs (webhook, snippets, shop info) and one for the customer (own CMS elements). The customer plugin depends on the generic one, never the reverse.
- **Check the core before building.** Use or extend what Shopware and Symfony offer.
- Cache context free data. Never cache cart, customer or customer group prices.

## Settings of the Administration

**Binding rule: everything that can be set in Shopware for the storefront shows in the headless storefront exactly as set.** A setting without effect is a bug. The merchant sees the switch and expects a result. The Twig storefront is the reference for the behaviour, the design stays your own.

The rule has no exempt area. It covers everything a merchant can maintain, and the list is not exhaustive:

| Area | Examples |
|---|---|
| System and plugin settings | registration, cart, listing, reviews, newsletter, basic information, SEO, own plugins |
| Login and registration | every field, see the table below |
| Sales channel | languages, currencies, countries, payment and shipping methods, domains, navigation and footer categories |
| Master data | countries, states, salutations, currencies, taxes, units, delivery times, customer groups, number and address formats |
| Manufacturers | name, logo, description, link |
| Images and media | cover, order of the gallery, alternative text, title, thumbnails, videos, 3D files, logos of payment and shipping methods |
| Shopping Experiences | order, sizing, backgrounds, spacing, visibility per device, CSS classes, every element option, overrides per category and product |
| Categories | type, link target, visibility in the navigation, picture, description, assigned layout |
| Listings | sorting and its default, filters and their order, display type of properties, products per page, variant display, badges |
| Product detail pages | assigned layout, variants, prices and tiers, properties, custom fields, cross selling, reviews, purchase limits, delivery time, downloads |
| Cart, checkout, account | promotions, rules, shipping costs, legal notices, order states, documents |
| Texts | snippets, translations with their fallback language, meta data |

1. List every setting: core config, plugin config, and the fields of every entity the storefront can show.
2. Mark each as used, core only, missing or not applicable, with the file that applies it.
3. Close every "missing" row. If a setting cannot work in a headless shop, the project owner decides, and the reason is written down and visible to the merchant. In this project the matrix had 603 settings, so plan it early.

### Login and registration

Every setting of `core.loginRegistration` counts, here the complete list of 6.7.17.1. Read `loginRegistration.xml` of the installed version, it grows with updates. Apply them in every place with the same fields: registration, guest checkout, profile, address book.

| Topic | Settings |
|---|---|
| Account or guest | `createCustomerAccountDefault`, `unusedGuestCustomerLifetime`, `allowCustomerDeletion` |
| Personal fields | `showSalutation`, `showTitleField`, `showAccountTypeSelection`, `showPhoneNumberField`, `phoneNumberFieldRequired`, `showBirthdayField`, `birthdayFieldRequired` |
| Address fields | `showAdditionalAddressField1`, `additionalAddressField1Required`, `showAdditionalAddressField2`, `additionalAddressField2Required`, `addressInputFieldArrangement` |
| Password and e-mail | `passwordMinLength`, `requirePasswordConfirmation`, `requireEmailConfirmation`, `pwdRecoverUrl` |
| Double opt-in | `doubleOptInRegistration`, `doubleOptInGuestOrder`, `doubleOptInDomain`, `doubleOptInResendInterval`, `confirmationUrl` |
| Law and privacy | `requireDataProtectionCheckbox`, `showLegalGuaranteeNotice`, `customerIpAddressesNotAnonymously` |
| Session | `invalidateSessionOnLogOut` |

Also read `systemWideLoginRegistration.xml`, the registration form of customer groups, and the country rules below. A field that is required in the Administration is required in the form and in the check on the server. Mails must link to pages of the headless storefront.

### Easy to miss

- Registration: account type, title, phone, birthday, second e-mail and password field, double opt-in, privacy checkbox, order of postcode and city.
- Country: `vatIdRequired`, `checkVatIdPattern`, `companyTax`, `postalCodeRequired`, `displayStateInRegistration`, `forceStateInRegistration`, `addressFormat`.
- Sales channel: `countryId` as the default country.
- Product: `regulationPrice`, `purchaseUnit`, `packUnit`, properties with `visibleOnProductDetailPage`, `featureSetId`, downloads.

A setting makes something possible, it does not change the design. With today's settings the page looks the same before and after the work.

## Shopping Experiences

- Pass CSS classes of sections, blocks and elements to the DOM, even when the shop has no styles for them.
- Render background colour, background image and sizing mode of sections and blocks exactly as configured. A full width section is full width.
- Ship every custom element with a block that contains it, so an editor drags one block and is done.
- Make the preview in the Administration look like the storefront.

## Cache and invalidation

- Tag cached data with entity ids and let a plugin send the changed tags to a signed endpoint of the frontend.
- **Map master data too**, not only products and categories: country, state, currency, tax, delivery time, property groups, product sorting, snippets, system config. A forgotten entity shows up as a setting that works hours later.
- With stale-while-revalidate the first requests after a change still show the old value. In a check, load the page several times, seconds apart, before calling it a bug.
- **A script that writes through the DAL and ends without a terminate event sends nothing** when the plugin collects its tags until `kernel.terminate` or `console.terminate`. Write through the Administration, the API or a console command.
- **Core HTTP cache:** on 6.7.17.1 with `CACHE_REWORK` off, no Store API answer came from the core cache. With the flag on, the default from 6.8, GET answers stayed old for up to 30 minutes in a simulation, even after an invalidation. A server that keeps its own cache should send `sw-cache-hash: not-cacheable` with its context free reads.
- **`CategoryIndexer` skips the SEO update when a category becomes inactive.** The address stays in the sitemap and the page keeps answering 200. Found by reading and testing 6.7.17.1; a subscriber on `category.written` can call the core `SeoUrlUpdater` for the ids.
- Restore settings after a test and confirm the restored value in the storefront, not only in the database.

## Store API behaviour

- `/context` accepts GET and PATCH in 6.7.
- A sales channel domain of a headless shop needs `isExternalStorefront=true`, otherwise no canonical SEO URLs are created.
- Saving an address empties every field that is not sent. Send department, phone, title and second address line back even when the form hides them.
- `change-profile` keeps the account type when `accountType` is not sent. Sent as `private`, it clears company and VAT IDs. Sent as `business` without `vatIds`, it clears the VAT IDs.
- Navigation routes can answer 204 without a body, for example without a footer or service category. Treat it as an empty list.
- The default search limit is 100 entries per page in the Store API and 500 in the Admin API.
- Product visibility is stored on the parent product only.
- A missing salutation is replaced by the default one.

## Business customers

- A business customer without a VAT ID gets the blocking cart error `vat-id-missing` when the country of the billing address sets `vatIdRequired`. Link the message to the place that solves it: the profile for a customer, the address step for a guest. Lead back to the checkout after saving.
- Offer the VAT ID field to a business guest even when the account type choice is off, otherwise the guest is stuck.
- `companyTax` gives tax free totals only to a business customer with company and VAT ID. The cart then has the tax free status, show it in cart, confirm step and order.
- The invoice prints the customer's VAT ID only with the document setting `displayCustomerVatId`. The default confirmation mail prints the company but not the department.

## Law and accessibility

These are the points the project had to cover for a shop in Germany. They are not legal advice.

- Lowest price of the last 30 days beside every announced reduction (PAngV section 11), on cards and in the search as well as on the product page.
- Essential characteristics of the goods on the last checkout step (BGB section 312j).
- Withdrawal function, consent before tracking and external videos, manufacturer data for the GPSR.
- WCAG 2.2 AA for every state, including error states: link the error summary to the fields, keep targets at 24 px or more, test at 320 px and 400 % zoom.

## Security

- Plan the Content Security Policy before the first component. Avoid inline event attributes and inline `<style>`.
- Start with report only, walk through every flow, then enforce.
- Serve SVG media with an own strict policy, an SVG can run scripts on the shop origin.
- Keep order codes, hashes and tokens out of access logs and error reports.
- `TRUSTED_PROXIES` has no effect since Shopware 6.6, use `SYMFONY_TRUSTED_PROXIES`. Without it all visitors behind the frontend share one address, and the rate limiters with them.
- Take third party sources (tag manager, analytics) into the policy at one central place.

## Performance

- Measure a production build only. The dev server says nothing about speed.
- Prices and stock in a cached page can be old, the cart corrects them. Show a notice when it does.
- Load dialogs, galleries, forms and filters with the first use or only on pages that show them.
- Keep dictionaries and full validation libraries out of the shared client bundle.
- Set a budget per page and let a check fail when it grows. Compare it with the size of the framework first, a budget below that size cannot be reached.

## Next.js only

- React, the runtime and the router alone took about 125 KB gzip of client JavaScript.
- Under `cacheComponents`, `notFound()` answers 200 with noindex and `permanentRedirect()` redirects in the browser. Real 301 and 404 answers have to come from `proxy.ts`.
- Nonces and static shells exclude each other out of the box: scripts of the stored shell carry no nonce. The project replaced a constant secret nonce per response in a layer around the HTTP server, with a logged fallback.
- `rewrites()` are fixed at build time. Use a route handler for a media origin that is known only at runtime.
- `next build` needs a reachable Shopware unless every read has a fallback. An image built without Shopware serves the outage page until it is refreshed after the start.

## Working with several agents

- Give each agent one small task with its own files, about 20 to 30 minutes. Agents with ten topics ran for three hours and blocked each other.
- Four agents at once were enough for a machine with 24 GB. Ten agents with own builds filled the memory and stopped the dev server.
- Keep one board file: agent, task, owned files, state. Agents ask each other directly about shared files.
- Commit small finished parts early, so nobody waits for uncommitted files.
- Run one joint production build per round from the committed state, and do all browser checks on it.
- Give every agent its own folder for scripts. Two agents using the same file name ran each other's script.

## Source

Own project notes, Shopware 6.7.17.1 and Next.js 16.5.3, recorded 2026-12-21 to 2026-12-22. The project is private, so these statements cannot be checked against a public page. Check version dependent statements against your Shopware version.
