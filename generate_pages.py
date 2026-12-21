import os

BASE_URL = "https://micro-hinge-tools.kdh8055.workers.dev"

PRESETS = [
    ("straight-living-hinge-svg", "Straight Living Hinge SVG Generator", "straight", 100, 60, 3.5, 20, 3, "Classic straight slit living hinge SVG cut pattern for bending plywood."),
    ("tight-lattice-hinge-svg", "Tight Lattice Living Hinge SVG Generator", "lattice", 80, 60, 3, 18, 2.5, "High-flexibility lattice living hinge SVG pattern for sharp 90° and 180° bends."),
    ("wave-living-hinge-pattern", "Wave Living Hinge Pattern SVG Maker", "wave", 100, 80, 4, 22, 3, "Decorative curved wave living hinge SVG cut file for boxes and book covers."),
    ("wide-bridge-hinge-svg", "Wide Bridge Sturdy Hinge SVG Generator", "doublet", 120, 80, 4, 24, 3.5, "Sturdy living hinge pattern SVG with wider wood bridges for heavy-duty bends."),
    ("book-cover-living-hinge-svg", "Book Cover Spine Living Hinge SVG", "wave", 60, 210, 3.5, 25, 3, "A5 wooden notebook spine living hinge SVG cut template."),
    ("round-box-living-hinge-svg", "Round Box Wrap Living Hinge SVG", "straight", 200, 60, 3.2, 18, 2.8, "Long bendable wrap living hinge SVG for cylindrical laser-cut boxes."),
    ("3mm-plywood-hinge-pattern", "3mm Plywood Living Hinge SVG Pattern", "straight", 90, 60, 3.5, 20, 3, "Optimized living hinge cut spacing for 3mm birch plywood."),
    ("6mm-mdf-living-hinge-svg", "6mm MDF Living Hinge SVG Generator", "doublet", 120, 80, 5, 28, 4, "Wider kerf living hinge SVG pattern for thicker 6mm MDF and wood."),
    ("acrylic-living-hinge-svg", "Bendable Acrylic Living Hinge SVG", "lattice", 80, 50, 2.8, 16, 2.5, "Fine lattice pattern SVG for experimenting with flexible cast acrylic."),
    ("wallet-spine-hinge-svg", "Wood Wallet Spine Living Hinge SVG", "lattice", 40, 100, 2.5, 16, 2, "Slim, high-flex wooden wallet spine living hinge cut file."),
    ("lamp-shade-living-hinge", "Lamp Shade Bendable Wood Hinge SVG", "wave", 180, 120, 4.5, 26, 3.5, "Decorative wave bendable pattern SVG for laser-cut wooden lampshades."),
    ("pencil-box-living-hinge", "Pencil Case Lid Living Hinge SVG", "straight", 50, 180, 3.2, 20, 2.8, "Living hinge SVG cut pattern for roll-top wooden pencil boxes."),
    ("wine-box-living-hinge-svg", "Wine Box Wrap Living Hinge SVG", "straight", 120, 260, 4, 24, 3, "Tall flexible spine living hinge SVG for laser-cut wine gift boxes."),
    ("bracelet-living-hinge-svg", "Wooden Cuff Bracelet Hinge SVG", "lattice", 140, 30, 2.5, 12, 2, "Micro lattice living hinge pattern for curved wooden bracelets."),
    ("mini-hinge-test-swatch-svg", "Living Hinge Test Swatch 60x40mm SVG", "straight", 60, 40, 3, 15, 2.5, "Quick scrap-wood test swatch SVG for dialing in laser living hinge settings."),
    ("card-holder-hinge-svg", "Business Card Case Hinge SVG", "lattice", 35, 90, 2.5, 15, 2, "Compact living hinge pattern for folding wooden business card holders."),
    ("journal-spine-wave-hinge", "Laser Cut Journal Spine Wave Hinge SVG", "wave", 50, 220, 3.5, 22, 3, "Curved wave spine SVG pattern for custom laser-cut wooden journals."),
    ("corner-wrap-hinge-90-deg", "90-Degree Corner Wrap Hinge SVG", "straight", 45, 80, 3, 18, 2.5, "Narrow 90-degree corner bending living hinge SVG for wooden trays."),
    ("decorative-scroll-hinge-svg", "Decorative Scroll Living Hinge SVG", "wave", 110, 90, 4.2, 24, 3.2, "Artistic curved living hinge SVG pattern for decorative wood projects."),
    ("clamshell-box-hinge-svg", "Clamshell Box Spine Hinge SVG", "doublet", 55, 140, 3.8, 22, 3.2, "Durable spine living hinge SVG for folding clamshell gift boxes."),
]

os.makedirs("templates", exist_ok=True)
with open("index.html", "r", encoding="utf-8") as f:
    base_html = f.read()

urls = [f"{BASE_URL}/"]

for slug, title, pat, w, h, col, seg, gap, desc in PRESETS:
    page = base_html
    page = page.replace("<title>Free Living Hinge &amp; Bendable Wood Pattern SVG Generator (Laser Cut)</title>", f"<title>Free {title}</title>")
    page = page.replace('content="Generate custom living hinge SVG cut patterns for bending plywood, MDF, and acrylic with a laser cutter. Adjust kerf, spacing, and pattern style in mm or inches."', f'content="{desc}"')
    page = page.replace("<h1>Living Hinge Pattern SVG Generator</h1>", f"<h1>{title}</h1>")
    page = page.replace(f'<option value="{pat}">', f'<option value="{pat}" selected>')
    page = page.replace('id="width" type="number" step="any" value="100"', f'id="width" type="number" step="any" value="{w}"')
    page = page.replace('id="height" type="number" step="any" value="60"', f'id="height" type="number" step="any" value="{h}"')
    page = page.replace('id="colSpace" type="number" step="any" value="3.5"', f'id="colSpace" type="number" step="any" value="{col}"')
    page = page.replace('id="segLen" type="number" step="any" value="20"', f'id="segLen" type="number" step="any" value="{seg}"')
    page = page.replace('id="gap" type="number" step="any" value="3"', f'id="gap" type="number" step="any" value="{gap}"')

    links_html = '<div style="margin-top:24px;font-size:12px;line-height:1.8;color:#9aa3b2;"><strong>More Living Hinge Patterns:</strong> '
    links_html += " · ".join([f'<a href="/templates/{s}.html" style="color:#38bdf8;text-decoration:none;">{t.replace("Free ","").replace(" Generator","")}</a>' for s, t, *_ in PRESETS])
    links_html += '</div>'
    page = page.replace("<!-- Future AdSense / Gumroad slot -->", links_html + "\n    <!-- Future AdSense / Gumroad slot -->")

    with open(f"templates/{slug}.html", "w", encoding="utf-8") as out:
        out.write(page)
    urls.append(f"{BASE_URL}/templates/{slug}.html")

sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sitemap += f"  <url><loc>{u}</loc></url>\n"
sitemap += "</urlset>\n"

with open("sitemap.xml", "w", encoding="utf-8") as f:
    f.write(sitemap)
print(f"Generated {len(PRESETS)} Living Hinge SEO pages.")
