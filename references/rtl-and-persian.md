# RTL and Persian UI Reference

## 1. Document setup

```html
<!doctype html>
<html lang="fa-IR" dir="rtl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="dark light">
</head>
```

- `lang` and `dir` on `<html>`, not on `<body>` or a wrapper.
- For bilingual pages, change `lang`/`dir` on the root and on foreign-language passages (`<span lang="en" dir="ltr">`).
- CSS `direction` on the root is acceptable but the HTML attribute is the source of truth.

## 2. Logical properties

| Avoid | Prefer |
|---|---|
| `margin-left` / `margin-right` | `margin-inline-start` / `margin-inline-end` |
| `padding-left` / `padding-right` | `padding-inline-start` / `padding-inline-end` |
| `left` / `right` | `inset-inline-start` / `inset-inline-end` |
| `text-align: left` | `text-align: start` |
| `float: left` | `float: inline-start` |
| `border-left` / `border-right` | `border-inline-start` / `border-inline-end` |
| `border-radius: 12px 0 0 12px` | logical corner radii (`border-start-start-radius`, …) |
| `transform: translateX(20px)` for layout | logical margins/grid; transforms only for motion |
| `background-position: left` | `background-position: inline-start` (or a pseudo-element) |

Shorthands: `margin-inline: A B` = start/end; `padding-block: A B` = top/bottom. Logical properties follow `dir`, so they work in both LTR and RTL.

## 3. Flex and grid

Flex and grid reverse visually in RTL automatically. That is usually correct, but confirm:

- Icon + label pairs: the icon appears on the start side (right in RTL). If the icon is decorative, this is fine.
- "Next/previous" controls: the arrow direction must match reading direction. Swap the icon or use a direction-aware class.
- Absolutely positioned decorations: `inset-inline-start` instead of `left`.
- `order` values are visual order; re-check them in both directions.
- `minmax(0, 1fr)` prevents long words from overflowing grid tracks.

## 4. Icons

Mirror only direction-bearing glyphs: back/next arrows, chevrons in "view more", send, indent, undo/redo, reply. Do not mirror:

- Logos and wordmarks.
- Checkmarks, warning triangles, info icons.
- Clocks, calendars (the icon itself), media play/pause.
- Search (magnifier is symmetrical), heart, cart, trash.

Use a utility class:

```css
[dir="rtl"] .icon-directional { transform: scaleX(-1); }
```

## 5. Persian typography

- Font: a Persian-first family (Vazirmatn, IRANSansX, Sahel, Estedad) self-hosted as WOFF2.
- Body line-height: `1.8`–`2.0`; headings `1.3`–`1.5`.
- Never negative `letter-spacing` on Persian/Arabic script; it breaks joining.
- Use `font-feature-settings` only if the font documents it; avoid forcing `ss01` styles you have not tested.
- Font sizes: body ≥ 16px mobile; form inputs ≥ 16px to avoid iOS zoom.
- Use ZWNJ (نیم‌فاصله, U+200C) correctly: «می‌شود», «نمی‌توان», «بی‌نهایت».
- Punctuation: «» for quotes, ؛ for semicolon, ، for comma, ؟ for question mark. Avoid mixing Latin `,` `;` `?` in Persian copy.
- Numbers inside Persian text may use Persian digits; keep dates and prices consistent across the site.

## 6. Digits and currency

Format at render time, keep raw values Latin:

```js
const fa = new Intl.NumberFormat("fa-IR");
fa.format(1500000); // ۱٬۵۰۰٬۰۰۰
```

```php
function fa_digits(string $value): string {
    return strtr($value, [
        '0' => '۰', '1' => '۱', '2' => '۲', '3' => '۳', '4' => '۴',
        '5' => '۵', '6' => '۶', '7' => '۷', '8' => '۸', '9' => '۹',
    ]);
}
```

Rules:

- Convert digits in the final display string, not in stored prices, order IDs, SKUs, or API payloads.
- If filtering HTML, only replace digits in text nodes; do not break attributes, CSS, or inline SVG.
- Check `input[type="number"]`/`tel`, `min`/`max`, and validation accept the values you display. Stored Latin, shown Persian is the safest pattern.
- Test prices with 6+ digits, discounts, percentages, and shipping thresholds.
- Currency label order: «۱٬۵۰۰٬۰۰۰ تومان» or «تومان ۱٬۵۰۰٬۰۰۰» — pick one and use it everywhere.

## 7. Bidi and mixed text

```html
<p>شماره سفارش: <bdi dir="ltr">#VP-1024</bdi></p>
<span class="ltr-value" dir="ltr">support@example.com</span>
```

```css
.ltr-value {
  direction: ltr;
  unicode-bidi: isolate;
  display: inline-block;
}
```

- Dynamic user content (names, product titles, addresses) should be isolated.
- Avoid inserting Latin variables directly inside Persian sentences without isolation; adjacent punctuation jumps.
- Use `<bdi>` for unknown-direction strings.
- URLs in RTL text: wrap in `<a dir="ltr">` or CSS isolation; do not manually type LRM marks when isolation works.

## 8. Forms in RTL

```css
label, .help, .error { text-align: start; }
input, textarea, select { text-align: start; }
input[type="email"], input[type="url"], input[type="tel"], input[type="password"] {
  direction: ltr;
  text-align: start; /* or right if the design prefers */
  unicode-bidi: isolate;
}
```

- Checkbox/radio groups read start-to-end.
- Error messages appear on the start side and are linked with `aria-describedby`.
- Custom select arrows: position with `inset-inline-end`; do not leave the native arrow pointing the wrong way.
- Number steppers: plus/minus order and keyboard arrows should feel natural; test RTL.
- Date pickers and phone masks need explicit RTL tests.

## 9. Component fixes

### Breadcrumbs

Use an ordered list with separators via CSS `::before` and logical margins. Test order and separator direction.

### Carousels and sliders

- Direction-aware slide order.
- Arrow buttons reversed or direction-aware.
- Keyboard arrows: "next" usually means reading direction; test.
- Dot indicators start at the first slide on the right in RTL.

### Tables

- `text-align: start`; numeric columns may stay LTR if readability improves.
- Avoid fixed `left`/`right` sticky columns; use logical insets.
- Horizontal scroll wrappers should scroll correctly in RTL; test in Chrome, Firefox, Safari.

### Mega menu and drawer

- Open direction matches the trigger side.
- `inset-inline-start` for drawer.
- Close button at the inline-end side.
- Focus returns to the trigger on close.

### Modals

- Header close button on inline-end.
- Content direction inherits RTL.
- Trap focus; restore on close.

## 10. RTL test matrix

For each critical page, check:

- [ ] `html[dir="rtl"]` and `lang="fa-IR"`.
- [ ] 390 / 768 / 1440 widths, no horizontal overflow.
- [ ] Dark and light themes.
- [ ] Header, mega menu, mobile drawer, focus states.
- [ ] Product cards with long Persian titles and mixed Latin names.
- [ ] Prices with 7+ digits, discounts, and currency label.
- [ ] Cart quantity stepper and remove action.
- [ ] Checkout labels, placeholders, errors, LTR email/phone.
- [ ] Forms: contact, newsletter, review, coupon.
- [ ] Breadcrumbs, pagination, sort dropdown, filters.
- [ ] Tables (orders, account) and empty states.
- [ ] Carousels/sliders (first/last slide, arrows).
- [ ] 404, search results, no-results state.
- [ ] Mixed text: «پاد ویپر بار ۵۰۰۰ پاف – Vaper Bar 5000» style titles.
- [ ] Mobile keyboard opening does not hide the submit button.

## 11. Common bugs

| Symptom | Likely cause | Fix |
|---|---|---|
| Content sticks to left | Physical `margin-left`/`left`/`text-align: left` | Logical properties |
| Icons look wrong | Directional icon not mirrored, or non-directional icon mirrored | Mirror only directional set |
| Email/phone punctuation jumps | No isolation | `dir="ltr"` + `unicode-bidi: isolate` |
| Layout overflows on mobile | Fixed widths, `minmax` missing, unbreakable Latin tokens | `min-width: 0`, `overflow-wrap: anywhere` |
| Prices show Latin digits | Formatting skipped on some pages | Centralize currency display |
| Negative letter-spacing | Global heading style | Remove for Persian |
| Select looks odd | Native arrow with custom padding | Custom arrow with logical inset |
| Theme toggle flips layout | Transform hardcoded for LTR | Logical transform/origin |
| Persian text renders thin | Wrong weight or broken ZWNJ | Self-host regular/bold files, fix copy |
