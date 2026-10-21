# {{company_name}} Brand Reference

## Colours
<!-- Q11.1–11.4 – confirmed values only -->

### Primary colours
| Name | HEX | Token | Use |
|---|---|---|---|
{{primary_colour_rows}}

### Semantic text tokens
| Token | HEX | Use |
|---|---|---|
{{text_token_rows}}

### UI tokens
| Token | HEX | Use |
|---|---|---|
{{ui_token_rows}}

### CSS custom properties
```css
:root {
{{css_variables}}
}
```

> {{colour_scale_note}} <!-- e.g. "Intermediate colour scale steps are not officially specified. Use only confirmed colours and tokens." -->

---

## Typography
<!-- Q12.1–12.2 -->
**Font: {{font_name}}.** Load via {{font_source}}. Office fallback: {{font_fallback}}.

### Type scale
| Style | Size | Line-height | Weight | Letter-spacing | Use |
|---|---|---|---|---|---|
{{type_scale_rows}}

### CSS ready reference
```css
{{type_scale_css}}
```

---

## Logo
<!-- Q13.1–13.2 -->

### Official variants – no others exist
| Variant | Background | Colours |
|---|---|---|
{{logo_variant_rows}}

### Logo rules (non-negotiable)
- **Position: {{logo_position}}**
- Never distort or scale with a different aspect ratio
- Never recolour individual elements
- Always embed the SVG source code below – never reconstruct from shapes
- Scale only via `width`/`height`
{{logo_extra_rules}}

### SVG Source Code – {{logo_variant_1_name}}
```svg
{{logo_variant_1_svg}}
```

### SVG Source Code – {{logo_variant_2_name}}
```svg
{{logo_variant_2_svg}}
```

---

## Graphic elements
<!-- Q14.1 – delete the section if none exist -->
### {{graphic_name}}
- Use: {{graphic_usage}}
- Position / size / rotation: {{graphic_position}}
- Allowed backgrounds: {{graphic_backgrounds}}

**PPTX note:** complex SVG graphics can render as opaque blocks. Rasterize to PNG first, e.g.:
```python
import cairosvg
png_bytes = cairosvg.svg2png(bytestring=svg_string.encode(), output_width=<2x width>, output_height=<2x height>, background_color="transparent")
```

```svg
{{graphic_svg}}
```

---

## Imagery, templates & accessibility
<!-- Q14.2–14.4 – delete what doesn't apply -->
{{imagery_rules}}

## Application examples
### Slide title (light)
{{example_light}}

### Slide title (dark)
{{example_dark}}
