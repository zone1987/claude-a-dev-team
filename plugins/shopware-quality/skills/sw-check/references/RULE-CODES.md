# Rule codes

## Contents

- [Administration](#administration)
- [Storefront and Twig](#storefront-and-twig)
- [PHP, DAL and Symfony](#php-dal-and-symfony)
- [False positives the script drops](#false-positives-the-script-drops)

Codes as `shopware-lsp` 0.3.61 reports them. Severity in brackets.

## Administration

- **admin.vue-i18n.tc-deprecated** [W]: `$tc()` is deprecated; replace with `$t()`, which pluralises itself.
- **admin.snippet.missing** [E]: the key is in no admin snippet file of any `de-DE`/`en-GB` JSON. Add it to
  the module's `snippet/*.json`.
- **admin.cms-element.not-found** [W]: a block slot names an element type no `registerCmsElement` registers.
- **admin.shopware-context.unknown-member** [W]: a member of `Shopware.Context.app`/`.api` that does not
  exist in this Shopware version.
- **admin.twig.migration.*** [W]: a removed `sw-*` component; the message names the `mt-*` replacement
  (`alert` to `mt-banner`, `loader` to `mt-loader`, `number-field` to `mt-number-field`,
  `switch-field` to `mt-switch`, and the other field components).
- **admin.component.deprecated** [H]: component deprecated for a later major (`sw-tabs` to `mt-tabs`).
- **admin.component.deprecated-prop** [H]: deprecated prop, e.g. `items` on `sw-entity-listing` (use `dataSource`).
- **admin.component.deprecated-block** [H]: overriding a Twig block that is deprecated in the core.

## Storefront and Twig

- **frontend.snippet.missing** [E] / **symfony.translation.key.missing** [W]: storefront snippet or
  translation key not found; for constraint messages the domain is `validators`.
- **theme.icon.missing** [E]: `sw_icon` names an icon absent from the given pack.
- **twig.function.deprecated** [H]: deprecated Twig function or argument.

## PHP, DAL and Symfony

- **php.arguments** / **php.returnType** [E]: no matching signature or return type mismatch
  (e.g. `json_encode` returns `false|string`).
- **php.undefined** [W]: unknown class; a global class used in a namespace without `use` or `\`
  fails at runtime.
- **php.deprecated** [H]: call to a deprecated method (DBAL `listTableColumns`, `getElements`).
- **php.unusedImport** [H]: unused `use`.
- **shopware.criteria.id-filter** [W]: pass IDs to `new Criteria($ids)` instead of an `id` filter.
- **shopware.php.repository.in_loop** [W]: repository call in a loop, an N+1 query.
- **shopware.php.internal.method_call** [W]: call to an `@internal` core method.
- **shopware.php.function.disallowed** [W]: a function the Shopware coding rules forbid.
- **symfony.services_xml.deprecated** [W]: `services.xml` is deprecated (tag v6.8.0); migrate to PHP config.
- **symfony.service.missing** / **symfony.parameter.missing** [E]: unknown service ID or container parameter.
- **twig.component.live_event.missing** [W]: a Live Component event without a listener.

## False positives the script drops

`--raw` shows them. Each was confirmed against the source line.

- **`X::empty()`** read as PHP's `empty()`, giving `bool given`/`got bool` in `php.arguments` and `php.returnType`.
- **iterable vs Collection**: `php.returnType` expecting `iterable<…, Entity>` and getting an `EntityCollection`.
- **Dynamic service IDs**: `symfony.service.missing` for `'.repository'` built by concatenation.
- **Array keys as parameters**: `symfony.parameter.missing` when the line has no `%name%`, `getParameter(` or `param(`.
- **Dynamic snippet keys**: keys that start or end with `.` and every snippet finding on a line that
  concatenates a key prefix with `~`.
- **CMS slot names**: `admin.cms-element.not-found` reporting a slot key (`'promise-1': { type: … }`).
- **Twig `sandboxed`**: the `include` deprecation on files that never pass `sandboxed`.
- **Duplicates**: `symfony.translation.key.missing` at the position of a `frontend.snippet.missing`.
