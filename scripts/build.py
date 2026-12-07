import base64
import html
import json
import mimetypes
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "products.json"
PUBLIC_DIR = ROOT / "public"

LOGO_SVG = """<svg width="46" height="40" viewBox="0 0 64 52" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Tianyi Power Logo">
  <path d="M2 4H27L35 17L23 35L16 24L22 15H9L2 4Z" fill="#FFFFFF"/>
  <path d="M32 4H43L37.5 13L32 4Z" fill="#FFFFFF"/>
  <path d="M48 4H60L31 50L25.5 41L48 4Z" fill="#FFFFFF"/>
</svg>"""


def format_chemistry(text: str) -> str:
    """Escape text and convert chemical formula digits (e.g. PbO2, PbSO4) to <sub>."""
    escaped = html.escape(text)
    return re.sub(r"([A-Za-z\)])(\d+)", r"\1<sub>\2</sub>", escaped)


def encode_image_data_uri(rel_path: str) -> str:
    """Read an image file relative to repo root and return a data URI."""
    img_path = ROOT / rel_path
    mime, _ = mimetypes.guess_type(img_path.name)
    if not mime:
        mime = "image/jpeg"
    b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def render_detail_page(company: dict, product: dict, img_uri: str) -> str:
    """Render a standalone 1:1 single-file HTML datasheet for one product."""
    address_html = "<br />".join(html.escape(line) for line in company["address"].splitlines())
    tagline_html = "<br />".join(html.escape(line) for line in company["tagline"])
    warning_lines = product["warning"]
    warning_html = "\n".join(
        f'          <p class="warning-text"{"" if i == 0 else " style=\"margin-bottom: 0;\""}>{html.escape(line)}</p>'
        for i, line in enumerate(warning_lines)
    )

    rows_html = []
    for row in product["hazardousComponents"]:
        cls_html = "<br />".join(html.escape(c) for c in row["classification"])
        rows_html.append(
            f"""              <tr>
                <td>{format_chemistry(row["name"])}</td>
                <td>{html.escape(row["cas"])}</td>
                <td>
                  {cls_html}
                </td>
                <td>{html.escape(row["concentration"])}</td>
              </tr>"""
        )
    table_body_html = "\n".join(rows_html)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, minimum-scale=0.5, maximum-scale=5.0, user-scalable=yes" />
  <title>{html.escape(product["headerModel"])} - {html.escape(company["brand"])}</title>
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <style>
    *, *::before, *::after {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    html, body {{
      min-height: 100%;
      background: #e9edf2;
      font-family: "Calibri", "Segoe UI", "Arial", "Helvetica Neue", sans-serif;
      color: #111111;
      -webkit-font-smoothing: antialiased;
    }}

    .header-back {{
      position: absolute;
      top: 50%;
      left: 12px;
      transform: translateY(-50%);
      z-index: 5;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 32px;
      height: 32px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.16);
      border: 1px solid rgba(255, 255, 255, 0.35);
      color: #ffffff;
      font-size: 16px;
      font-weight: 700;
      text-decoration: none;
      transition: background 0.15s ease;
    }}

    .header-back:hover {{
      background: rgba(255, 255, 255, 0.28);
    }}

    .viewport {{
      display: flex;
      justify-content: center;
      align-items: flex-start;
      padding: 24px 12px;
      min-height: 100vh;
    }}

    .page {{
      width: 724px;
      min-height: 1024px;
      background: #ffffff;
      box-shadow: 0 8px 30px rgba(15, 23, 42, 0.12);
      position: relative;
      overflow: hidden;
      flex-shrink: 0;
    }}

    /* Header Banner */
    .header {{
      position: relative;
      width: 100%;
      height: 99px;
      background: #f1f1f1;
      overflow: hidden;
    }}

    .header-blue-poly {{
      position: absolute;
      top: 0;
      left: 0;
      width: 270px;
      height: 91px;
      background: #0d3280;
      clip-path: polygon(0 0, 218px 0, 263px 91px, 0 91px);
      z-index: 2;
    }}

    .header-bottom-bar {{
      position: absolute;
      bottom: 0;
      left: 0;
      width: 100%;
      height: 9px;
      background: #0d3280;
      z-index: 3;
    }}

    .brand-block {{
      position: absolute;
      top: 16px;
      left: 56px;
      z-index: 4;
      display: flex;
      flex-direction: column;
      align-items: center;
      width: 132px;
    }}

    .brand-name {{
      margin-top: 5px;
      color: #ffffff;
      font-size: 13px;
      font-weight: 600;
      letter-spacing: 0.7px;
      line-height: 1;
      white-space: nowrap;
    }}

    .header-right {{
      position: absolute;
      top: 17px;
      right: 45px;
      z-index: 4;
      text-align: right;
      color: #0d3280;
    }}

    .header-model {{
      font-size: 21px;
      font-weight: 800;
      letter-spacing: 0.4px;
      line-height: 1.15;
      padding-bottom: 5px;
      border-bottom: 1.5px solid #0d3280;
      display: inline-block;
      min-width: 216px;
      text-align: right;
    }}

    .header-tagline {{
      margin-top: 4px;
      font-size: 8.8px;
      font-weight: 700;
      line-height: 1.28;
      letter-spacing: 0.2px;
      text-transform: uppercase;
      color: #0d3280;
    }}

    /* Main Body */
    .content {{
      padding: 36px 84px 36px 92px;
    }}

    .doc-title {{
      font-size: 18.5px;
      font-weight: 700;
      color: #000000;
      margin-bottom: 15px;
      letter-spacing: -0.1px;
    }}

    .top-grid {{
      position: relative;
      min-height: 196px;
    }}

    .spec-list-top {{
      max-width: 325px;
    }}

    .spec-line {{
      font-size: 11.5px;
      line-height: 1.25;
      color: #111111;
      margin-bottom: 13px;
    }}

    .spec-line sub {{
      font-size: 8px;
      vertical-align: sub;
      line-height: 0;
    }}

    .battery-photo {{
      position: absolute;
      top: 1px;
      right: 19px;
      width: 210px;
      height: 174px;
      object-fit: contain;
      display: block;
      user-select: none;
    }}

    .spec-list-full {{
      margin-top: 2px;
    }}

    .address-row {{
      display: flex;
      align-items: flex-start;
      font-size: 11.5px;
      line-height: 1.45;
      margin-bottom: 12px;
    }}

    .address-label {{
      white-space: pre;
      flex-shrink: 0;
    }}

    .contact-row {{
      display: flex;
      align-items: center;
      gap: 46px;
      font-size: 11.5px;
      line-height: 1.3;
      margin-bottom: 12px;
    }}

    /* Warning Section */
    .warning-section {{
      margin-top: 2px;
      margin-bottom: 14px;
    }}

    .warning-heading {{
      display: flex;
      align-items: center;
      gap: 5px;
      font-size: 11.5px;
      font-weight: 700;
      margin-bottom: 12px;
    }}

    .warning-text {{
      font-size: 11.2px;
      line-height: 1.25;
      margin-bottom: 12px;
    }}

    /* Icons Section */
    .icons-section {{
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      margin-top: 12px;
      margin-bottom: 18px;
      padding-right: 4px;
    }}

    .icons-left {{
      display: flex;
      flex-direction: column;
      gap: 10px;
    }}

    .icons-left-top {{
      display: flex;
      align-items: flex-start;
      gap: 46px;
      padding-left: 2px;
    }}

    .icon-unit {{
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
    }}

    .pb-caption {{
      margin-top: 3px;
      font-size: 11.5px;
      font-weight: 700;
      letter-spacing: 2px;
      color: #111111;
    }}

    .extinguisher-caption {{
      margin-top: 3px;
      font-size: 9px;
      font-weight: 600;
      line-height: 1.15;
      color: #111111;
    }}

    .icons-left-bottom {{
      display: flex;
      align-items: center;
      gap: 16px;
      padding-left: 4px;
    }}

    .icons-right {{
      display: flex;
      flex-direction: column;
      align-items: center;
      padding-top: 2px;
    }}

    .bin-pb-caption {{
      margin-top: 2px;
      font-size: 30px;
      font-weight: 400;
      letter-spacing: 1px;
      line-height: 1;
      color: #222222;
    }}

    /* Hazardous Components Table */
    .table-section {{
      margin-top: 6px;
    }}

    .table-heading {{
      font-size: 11.5px;
      font-weight: 700;
      margin-bottom: 6px;
      color: #111111;
    }}

    table.haz-table {{
      width: 100%;
      border-collapse: collapse;
      table-layout: fixed;
      font-size: 11px;
      line-height: 1.38;
      color: #111111;
    }}

    table.haz-table th,
    table.haz-table td {{
      border: 1px solid #444444;
      text-align: center;
      vertical-align: middle;
      padding: 6px 6px;
      font-weight: 400;
    }}

    table.haz-table th {{
      padding: 8px 6px;
      font-size: 11.2px;
    }}

    table.haz-table col.col-name {{ width: 37%; }}
    table.haz-table col.col-cas  {{ width: 17.5%; }}
    table.haz-table col.col-cls  {{ width: 28.5%; }}
    table.haz-table col.col-conc {{ width: 17%; }}

    .footer-url {{
      margin-top: 14px;
      text-align: right;
      font-size: 11px;
    }}

    .footer-url a {{
      color: #163a70;
      text-decoration: none;
    }}

    .footer-url a:hover {{
      text-decoration: underline;
    }}

    @media (max-width: 747px) {{
      .viewport {{
        padding: 0;
        background: #ffffff;
        display: block;
      }}
      .page {{
        width: 100%;
        min-height: auto;
        box-shadow: none;
        border-radius: 0;
      }}
      .header {{
        height: auto;
        padding: 12px 14px 16px;
        background: linear-gradient(135deg, #0d3280 0%, #0d3280 56%, #f1f1f1 56.2%, #f1f1f1 100%);
        border-bottom: 6px solid #0d3280;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 8px;
      }}
      .header-blue-poly,
      .header-bottom-bar {{
        display: none;
      }}
      .header-left-mobile {{
        display: flex;
        align-items: center;
        gap: 10px;
      }}
      .header-back {{
        position: static;
        transform: none;
        width: 30px;
        height: 30px;
        font-size: 15px;
        flex-shrink: 0;
      }}
      .brand-block {{
        position: static;
        width: auto;
        align-items: center;
      }}
      .brand-block svg {{
        width: 34px;
        height: 29px;
      }}
      .brand-name {{
        font-size: 10.5px;
        margin-top: 3px;
      }}
      .header-right {{
        position: static;
        text-align: right;
      }}
      .header-model {{
        font-size: 16px;
        min-width: auto;
        padding-bottom: 3px;
      }}
      .header-tagline {{
        font-size: 7.5px;
      }}
      .content {{
        padding: 20px 16px 28px;
      }}
      .doc-title {{
        font-size: 20px;
        margin-bottom: 12px;
      }}
      .top-grid {{
        display: flex;
        flex-direction: column-reverse;
        min-height: auto;
        gap: 14px;
        margin-bottom: 6px;
      }}
      .battery-photo {{
        position: static;
        width: 100%;
        max-width: 240px;
        height: auto;
        margin: 4px auto 6px;
      }}
      .spec-list-top {{
        max-width: 100%;
      }}
      .spec-line {{
        font-size: 14px;
        line-height: 1.45;
        margin-bottom: 8px;
      }}
      .address-row {{
        font-size: 14px;
        line-height: 1.45;
        margin-bottom: 8px;
        flex-direction: column;
        gap: 2px;
      }}
      .contact-row {{
        font-size: 14px;
        flex-direction: column;
        align-items: flex-start;
        gap: 6px;
        margin-bottom: 14px;
      }}
      .warning-section {{
        background: #f8fafc;
        border: 1px solid #cbd5e1;
        border-radius: 8px;
        padding: 12px 14px;
        margin-bottom: 18px;
      }}
      .warning-heading {{
        font-size: 14px;
        margin-bottom: 6px;
      }}
      .warning-text {{
        font-size: 13.5px;
        line-height: 1.45;
        margin-bottom: 6px;
      }}
      .icons-section {{
        flex-wrap: wrap;
        gap: 18px;
        justify-content: space-around;
        padding: 8px 0;
      }}
      .icons-left {{
        align-items: center;
      }}
      .icons-left-top {{
        gap: 28px;
        padding-left: 0;
      }}
      .icons-left-bottom {{
        padding-left: 0;
      }}
      .table-heading {{
        font-size: 14.5px;
        margin-bottom: 8px;
      }}
      .table-scroll {{
        width: 100%;
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
      }}
      table.haz-table {{
        min-width: 520px;
        font-size: 12.5px;
      }}
      table.haz-table th {{
        font-size: 12.5px;
      }}
      .footer-url {{
        margin-top: 18px;
        text-align: center;
        font-size: 13px;
      }}
    }}

    @media print {{
      .header-back {{
        display: none !important;
      }}
      html, body {{
        background: #ffffff;
      }}
      .viewport {{
        padding: 0;
      }}
      .page {{
        box-shadow: none;
      }}
    }}
  </style>
</head>
<body>
  <div class="viewport">
    <main class="page">
      <!-- Header Banner -->
      <header class="header">
        <div class="header-blue-poly"></div>
        <div class="header-bottom-bar"></div>

        <div class="header-left-mobile">
          <a class="header-back" href="/" aria-label="Back to all datasheets" title="Back to all datasheets">←</a>
          <div class="brand-block">
            {LOGO_SVG}
            <div class="brand-name">{html.escape(company["brand"])}</div>
          </div>
        </div>

        <div class="header-right">
          <div class="header-model">{html.escape(product["headerModel"])}</div>
          <div class="header-tagline">
            {tagline_html}
          </div>
        </div>
      </header>

      <!-- Document Body -->
      <section class="content">
        <h1 class="doc-title">Model: {html.escape(product["model"])}</h1>

        <div class="top-grid">
          <div class="spec-list-top">
            <p class="spec-line">Model Name: {html.escape(product["modelName"])}</p>
            <p class="spec-line">{html.escape(product["description"])}</p>
            <p class="spec-line">Battery Type:{html.escape(product["batteryType"])}</p>
            <p class="spec-line">Battery Size: {html.escape(product["size"])}</p>
            <p class="spec-line">Rated Capacity: {html.escape(product["capacity"])}</p>
            <p class="spec-line">Rated Voltage:{html.escape(product["voltage"])}</p>
            <p class="spec-line">Weight: {html.escape(product["weight"])}</p>
            <p class="spec-line">Chemistry: {format_chemistry(product["chemistry"])}</p>
          </div>

          <img
            class="battery-photo"
            src="{img_uri}"
            alt="{html.escape(product["headerModel"])} {html.escape(product["modelName"])}"
          />
        </div>

        <div class="spec-list-full">
          <p class="spec-line">Manufacturer: {html.escape(company["manufacturer"])}</p>
          <div class="address-row">
            <span class="address-label">Address: </span>
            <span>{address_html}</span>
          </div>
          <div class="contact-row">
            <span>Email: {html.escape(company["email"])}</span>
            <span>Phone: {html.escape(company["phone"])}</span>
          </div>
        </div>

        <!-- Warning -->
        <div class="warning-section">
          <div class="warning-heading">
            <svg width="15" height="14" viewBox="0 0 24 22" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
              <path d="M12 1.5L22.8 20.5H1.2L12 1.5Z" stroke="#111111" stroke-width="1.8" stroke-linejoin="round" fill="none"/>
              <path d="M12 8V14" stroke="#111111" stroke-width="2" stroke-linecap="round"/>
              <circle cx="12" cy="17.3" r="1.1" fill="#111111"/>
            </svg>
            <span>WARNING:</span>
          </div>
{warning_html}
        </div>

        <!-- Certification & Safety Icons -->
        <div class="icons-section">
          <div class="icons-left">
            <div class="icons-left-top">
              <div class="icon-unit">
                <svg width="54" height="50" viewBox="0 0 100 92" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Pb Recycling">
                  <path d="M43 10 L58 10 L69 29 L74 26 L68 41 L52 38 L57 35 L48 20 L38 20 Z" fill="#FFFFFF" stroke="#111111" stroke-width="3.2" stroke-linejoin="round"/>
                  <path d="M75 46 L83 60 L75 74 L54 74 L54 80 L41 68 L54 56 L54 62 L69 62 L63 52 Z" fill="#FFFFFF" stroke="#111111" stroke-width="3.2" stroke-linejoin="round"/>
                  <path d="M36 74 L20 74 L13 60 L23 42 L18 39 L34 33 L41 48 L36 45 L27 61 L36 61 Z" fill="#FFFFFF" stroke="#111111" stroke-width="3.2" stroke-linejoin="round"/>
                </svg>
                <div class="pb-caption">Pb</div>
              </div>

              <div class="icon-unit">
                <svg width="44" height="56" viewBox="0 0 64 80" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Dry powder fire extinguisher">
                  <path d="M24 10H36L42 7" stroke="#222222" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
                  <path d="M25 14H36L42 18" stroke="#222222" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
                  <rect x="27" y="10" width="7" height="10" fill="#222222"/>
                  <path d="M34 15C41 15 44 19 46 25" stroke="#222222" stroke-width="2.5" fill="none"/>
                  <polygon points="43,23 56,28 50,36 44,28" fill="#222222"/>
                  <path d="M21 29C21 23 25 20 30.5 20C36 20 40 23 40 29V71C40 73 38.5 74 36.5 74H24.5C22.5 74 21 73 21 71V29Z" fill="#222222"/>
                  <rect x="23" y="38" width="15" height="10" rx="1" fill="#FFFFFF"/>
                </svg>
                <div class="extinguisher-caption">Dry powder<br />fire extinguisher</div>
              </div>
            </div>

            <div class="icons-left-bottom">
              <svg width="76" height="42" viewBox="0 0 110 60" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="UL Recognized Component">
                <path d="M6 54L18 8H42C51 8 56 13 56 21C56 29 50 34 42 35L52 54H38L30 36H22L17 54H6ZM24 27H36C41 27 44 25 44 21C44 18 41 16 36 16H27L24 27Z" fill="#222222"/>
                <path d="M52 18H64V38C64 43 67 45 72 45C77 45 80 43 80 38V18H92V39C92 50 84 55 72 55C60 55 52 50 52 39V18Z" fill="#222222"/>
                <circle cx="101" cy="14" r="7" stroke="#222222" stroke-width="1.6"/>
                <text x="101" y="17.5" text-anchor="middle" font-family="Arial, sans-serif" font-size="9.5" font-weight="700" fill="#222222">R</text>
              </svg>

              <svg width="62" height="42" viewBox="0 0 88 60" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="CE Mark">
                <path d="M36 11C22 11 12 20 12 31C12 42 22 51 36 51V43C27 43 20 38 20 31C20 24 27 19 36 19V11Z" fill="#222222"/>
                <path d="M74 11C60 11 50 20 50 31C50 42 60 51 74 51V43C65 43 59 39 58 34H71V28H58C59 23 65 19 74 19V11Z" fill="#222222"/>
              </svg>
            </div>
          </div>

          <div class="icons-right">
            <svg width="96" height="82" viewBox="0 0 110 95" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Do not dispose in regular trash - Pb">
              <polygon points="32,22 76,22 71,72 37,72" stroke="#222222" stroke-width="2.4" fill="#FFFFFF" stroke-linejoin="round"/>
              <path d="M28 22H80L77 15H31L28 22Z" stroke="#222222" stroke-width="2.4" fill="#FFFFFF" stroke-linejoin="round"/>
              <rect x="48" y="10" width="12" height="5" rx="1" stroke="#222222" stroke-width="2.2" fill="#FFFFFF"/>
              <rect x="75" y="20" width="5" height="6" fill="#222222"/>
              <rect x="42" y="33" width="24" height="6" fill="#222222"/>
              <circle cx="69" cy="75" r="6" stroke="#222222" stroke-width="2.4" fill="#FFFFFF"/>
              <circle cx="69" cy="75" r="2" fill="#222222"/>
              <rect x="38" y="72" width="5" height="7" fill="#222222"/>
              <line x1="10" y1="14" x2="98" y2="86" stroke="#222222" stroke-width="2.4" stroke-linecap="round"/>
              <line x1="98" y1="14" x2="10" y2="86" stroke="#222222" stroke-width="2.4" stroke-linecap="round"/>
            </svg>
            <div class="bin-pb-caption">Pb</div>
          </div>
        </div>

        <!-- Hazardous Components Table -->
        <div class="table-section">
          <h2 class="table-heading">Hazardous components</h2>
          <div class="table-scroll">
          <table class="haz-table">
            <colgroup>
              <col class="col-name" />
              <col class="col-cas" />
              <col class="col-cls" />
              <col class="col-conc" />
            </colgroup>
            <thead>
              <tr>
                <th>Chemical Name</th>
                <th>CAS-No.</th>
                <th>Classification<br />(GB30000-2013)</th>
                <th>Concentration</th>
              </tr>
            </thead>
            <tbody>
{table_body_html}
            </tbody>
          </table>
          </div>
        </div>

        <div class="footer-url">
          <a href="{html.escape(company["website"])}" target="_blank" rel="noopener noreferrer">{html.escape(company["website"])}</a>
        </div>
      </section>
    </main>
  </div>
</body>
</html>
"""


def render_image_page(company: dict, product: dict, sheet_img_uri: str) -> str:
    """Render a pure-image detail page showing the original datasheet image."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, minimum-scale=0.5, maximum-scale=5.0, user-scalable=yes" />
  <title>{html.escape(product["headerModel"])} Original Image - {html.escape(company["brand"])}</title>
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html, body {{
      min-height: 100%;
      background: #e9edf2;
      font-family: "Calibri", "Segoe UI", "Arial", sans-serif;
    }}
    .top-bar {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 10px 14px;
      background: #0d3280;
      color: #ffffff;
    }}
    .back-link {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 12px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.16);
      border: 1px solid rgba(255, 255, 255, 0.35);
      color: #ffffff;
      font-size: 13px;
      font-weight: 600;
      text-decoration: none;
    }}
    .title-text {{
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 0.3px;
    }}
    .sheet-wrap {{
      display: flex;
      justify-content: center;
      padding: 16px 8px 32px;
    }}
    .sheet-img {{
      width: 100%;
      max-width: 724px;
      height: auto;
      display: block;
      background: #ffffff;
      box-shadow: 0 8px 28px rgba(15, 23, 42, 0.14);
    }}
    @media (max-width: 600px) {{
      .sheet-wrap {{ padding: 0; }}
      .sheet-img {{ box-shadow: none; }}
    }}
    @media print {{
      .top-bar {{ display: none !important; }}
      body {{ background: #ffffff; }}
      .sheet-wrap {{ padding: 0; }}
      .sheet-img {{ box-shadow: none; max-width: 100%; }}
    }}
  </style>
</head>
<body>
  <header class="top-bar">
    <a class="back-link" href="/">← All Datasheets</a>
    <span class="title-text">{html.escape(product["headerModel"])}</span>
  </header>
  <main class="sheet-wrap">
    <img class="sheet-img" src="{sheet_img_uri}" alt="{html.escape(product["headerModel"])} Original Datasheet" />
  </main>
</body>
</html>
"""


def render_home_page(company: dict, products: list, images: dict) -> str:
    """Render the product datasheet directory homepage."""
    series_list = []
    for p in products:
        if p["series"] not in series_list:
            series_list.append(p["series"])

    filter_buttons = ['<button class="chip active" data-series="all" type="button">All</button>']
    for s in series_list:
        filter_buttons.append(
            f'<button class="chip" data-series="{html.escape(s)}" type="button">{html.escape(s)} Series</button>'
        )
    filters_html = "\n          ".join(filter_buttons)

    cards_html = []
    for p in products:
        slug = html.escape(p["slug"])
        search_blob = " ".join([p["model"], p["headerModel"], p["voltage"], p["capacity"], p["size"], p["series"]]).lower()
        cards_html.append(
            f"""        <article class="card" data-series="{html.escape(p["series"])}" data-search="{html.escape(search_blob)}">
          <a class="card-thumb-wrap" href="/{slug}/" aria-label="View {html.escape(p["headerModel"])} datasheet">
            <img class="card-thumb" src="{images[p["slug"]]}" alt="{html.escape(p["headerModel"])}" />
          </a>
          <div class="card-body">
            <div class="card-head">
              <span class="badge">{html.escape(p["series"])}</span>
              <h2 class="card-title">{html.escape(p["headerModel"])}</h2>
            </div>
            <p class="card-sub">{html.escape(p["modelName"])}</p>
            <dl class="spec-grid">
              <div><dt>Voltage</dt><dd>{html.escape(p["voltage"])}</dd></div>
              <div><dt>Capacity</dt><dd>{html.escape(p["capacity"])}</dd></div>
              <div><dt>Size</dt><dd>{html.escape(p["size"])}</dd></div>
              <div><dt>Weight</dt><dd>{html.escape(p["weight"])}</dd></div>
            </dl>
            <div class="card-actions">
              <a class="btn-primary" href="/{slug}/">View Datasheet</a>
              <a class="btn-secondary" href="/{slug}/image/" style="text-decoration:none;">Image</a>
              <button class="btn-secondary copy-btn" type="button" data-path="/{slug}/">Copy</button>
            </div>
          </div>
        </article>"""
        )

    cards_joined = "\n".join(cards_html)
    tagline_html = " · ".join(html.escape(t) for t in company["tagline"])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, minimum-scale=0.5, maximum-scale=5.0, user-scalable=yes" />
  <title>Product Technical Datasheets - {html.escape(company["brand"])}</title>
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <style>
    *, *::before, *::after {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    body {{
      min-height: 100vh;
      background: #f3f5f8;
      color: #0f172a;
      font-family: "Calibri", "Segoe UI", "Arial", "Helvetica Neue", sans-serif;
      -webkit-font-smoothing: antialiased;
      display: flex;
      flex-direction: column;
    }}

    /* Branded Top Banner */
    .top-banner {{
      position: relative;
      background: #f1f1f1;
      border-bottom: 8px solid #0d3280;
      overflow: hidden;
    }}

    .banner-inner {{
      max-width: 1120px;
      margin: 0 auto;
      padding: 20px 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 20px;
      position: relative;
      z-index: 2;
    }}

    .banner-blue-bg {{
      position: absolute;
      top: 0;
      left: 0;
      bottom: 0;
      width: 340px;
      background: #0d3280;
      clip-path: polygon(0 0, 290px 0, 340px 100%, 0 100%);
      z-index: 1;
    }}

    .brand-group {{
      display: flex;
      align-items: center;
      gap: 14px;
      color: #ffffff;
      text-decoration: none;
    }}

    .brand-text {{
      display: flex;
      flex-direction: column;
    }}

    .brand-title {{
      font-size: 18px;
      font-weight: 700;
      letter-spacing: 0.8px;
    }}

    .brand-tagline {{
      font-size: 10px;
      letter-spacing: 0.4px;
      opacity: 0.88;
      margin-top: 2px;
    }}

    .banner-right {{
      text-align: right;
    }}

    .page-heading {{
      font-size: 22px;
      font-weight: 800;
      color: #0d3280;
      line-height: 1.2;
    }}

    .home-link {{
      display: inline-block;
      margin-top: 4px;
      font-size: 13px;
      color: #163a70;
      text-decoration: none;
    }}

    .home-link:hover {{
      text-decoration: underline;
    }}

    /* Main Container */
    .container {{
      width: 100%;
      max-width: 1120px;
      margin: 0 auto;
      padding: 28px 24px 48px;
      flex: 1;
    }}

    /* Toolbar */
    .toolbar {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
      margin-bottom: 24px;
      background: #ffffff;
      padding: 14px 18px;
      border-radius: 12px;
      border: 1px solid #e2e8f0;
      box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
    }}

    .search-wrap {{
      flex: 1 1 260px;
      max-width: 380px;
      position: relative;
    }}

    .search-input {{
      width: 100%;
      padding: 9px 14px;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      font-size: 14px;
      outline: none;
      transition: border-color 0.15s ease, box-shadow 0.15s ease;
    }}

    .search-input:focus {{
      border-color: #0d3280;
      box-shadow: 0 0 0 3px rgba(13, 50, 128, 0.12);
    }}

    .filters {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
    }}

    .chip {{
      padding: 7px 14px;
      border-radius: 999px;
      border: 1px solid #cbd5e1;
      background: #ffffff;
      color: #334155;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s ease;
    }}

    .chip:hover {{
      border-color: #0d3280;
      color: #0d3280;
    }}

    .chip.active {{
      background: #0d3280;
      border-color: #0d3280;
      color: #ffffff;
    }}

    /* Grid */
    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
      gap: 20px;
    }}

    .card {{
      background: #ffffff;
      border: 1px solid #e2e8f0;
      border-radius: 14px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
      transition: transform 0.16s ease, box-shadow 0.16s ease;
    }}

    .card:hover {{
      transform: translateY(-2px);
      box-shadow: 0 10px 24px rgba(13, 50, 128, 0.1);
    }}

    .card-thumb-wrap {{
      background: #ffffff;
      padding: 20px;
      height: 190px;
      display: flex;
      align-items: center;
      justify-content: center;
      border-bottom: 1px solid #f1f5f9;
    }}

    .card-thumb {{
      max-width: 100%;
      max-height: 150px;
      object-fit: contain;
    }}

    .card-body {{
      padding: 18px;
      display: flex;
      flex-direction: column;
      flex: 1;
    }}

    .card-head {{
      display: flex;
      align-items: center;
      gap: 8px;
      margin-bottom: 4px;
    }}

    .badge {{
      display: inline-block;
      padding: 2px 8px;
      border-radius: 6px;
      background: #e8eef9;
      color: #0d3280;
      font-size: 11.5px;
      font-weight: 700;
      flex-shrink: 0;
    }}

    .card-title {{
      font-size: 18px;
      font-weight: 700;
      color: #0f172a;
    }}

    .card-sub {{
      font-size: 13px;
      color: #475569;
      margin-bottom: 14px;
    }}

    .spec-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px 12px;
      padding: 12px;
      background: #f8fafc;
      border-radius: 8px;
      margin-bottom: 16px;
      font-size: 12.5px;
    }}

    .spec-grid dt {{
      color: #64748b;
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.3px;
    }}

    .spec-grid dd {{
      color: #0f172a;
      font-weight: 600;
      margin-top: 1px;
    }}

    .card-actions {{
      margin-top: auto;
      display: flex;
      gap: 10px;
    }}

    .btn-primary {{
      flex: 1;
      text-align: center;
      padding: 9px 12px;
      border-radius: 8px;
      background: #0d3280;
      color: #ffffff;
      font-size: 13.5px;
      font-weight: 600;
      text-decoration: none;
      transition: background 0.15s ease;
    }}

    .btn-primary:hover {{
      background: #09245e;
    }}

    .btn-secondary {{
      padding: 9px 12px;
      border-radius: 8px;
      border: 1px solid #cbd5e1;
      background: #ffffff;
      color: #334155;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      transition: border-color 0.15s ease, color 0.15s ease;
    }}

    .btn-secondary:hover {{
      border-color: #0d3280;
      color: #0d3280;
    }}

    .empty-state {{
      display: none;
      text-align: center;
      padding: 48px 16px;
      color: #64748b;
      font-size: 15px;
    }}

    footer {{
      border-top: 1px solid #e2e8f0;
      background: #ffffff;
      padding: 16px 24px;
      text-align: center;
      font-size: 12.5px;
      color: #64748b;
    }}

    footer a {{
      color: #0d3280;
      text-decoration: none;
    }}

    @media (max-width: 700px) {{
      .banner-blue-bg {{
        display: none;
      }}
      .top-banner {{
        background: #f1f1f1;
        border-bottom: 5px solid #0d3280;
      }}
      .banner-inner {{
        flex-direction: column;
        align-items: stretch;
        padding: 0;
        gap: 0;
      }}
      .brand-group {{
        background: #0d3280;
        padding: 12px 16px;
      }}
      .brand-group svg {{
        width: 38px;
        height: 30px;
      }}
      .brand-title {{
        font-size: 16px;
      }}
      .banner-right {{
        text-align: left;
        width: 100%;
        padding: 10px 16px 12px;
      }}
      .page-heading {{
        font-size: 18px;
      }}
      .container {{
        padding: 16px 14px 36px;
      }}
      .toolbar {{
        padding: 12px;
        gap: 10px;
        margin-bottom: 16px;
      }}
      .search-wrap {{
        max-width: 100%;
      }}
      .search-input {{
        font-size: 16px;
        padding: 10px 12px;
      }}
      .filters {{
        width: 100%;
        flex-wrap: nowrap;
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
        padding-bottom: 2px;
      }}
      .chip {{
        white-space: nowrap;
        min-height: 38px;
        padding: 8px 14px;
      }}
      .grid {{
        grid-template-columns: 1fr;
        gap: 14px;
      }}
      .btn-primary,
      .btn-secondary {{
        min-height: 44px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 14.5px;
      }}
    }}
  </style>
</head>
<body>
  <header class="top-banner">
    <div class="banner-blue-bg"></div>
    <div class="banner-inner">
      <a class="brand-group" href="/">
        {LOGO_SVG}
        <div class="brand-text">
          <span class="brand-title">{html.escape(company["brand"])}</span>
          <span class="brand-tagline">{tagline_html}</span>
        </div>
      </a>
      <div class="banner-right">
        <h1 class="page-heading">Product Technical Datasheets</h1>
        <a class="home-link" href="{html.escape(company["website"])}" target="_blank" rel="noopener noreferrer">{html.escape(company["website"])}</a>
      </div>
    </div>
  </header>

  <main class="container">
    <div class="toolbar">
      <div class="search-wrap">
        <input id="searchInput" class="search-input" type="search" placeholder="Search model, voltage, capacity (e.g. 6FM7, 7Ah)..." aria-label="Search datasheets" />
      </div>
      <div class="filters">
          {filters_html}
      </div>
    </div>

    <section class="grid" id="productGrid">
{cards_joined}
    </section>

    <div id="emptyState" class="empty-state">
      No matching product datasheets found.
    </div>
  </main>

  <footer>
    <span>{html.escape(company["manufacturer"])} · </span>
    <a href="{html.escape(company["website"])}" target="_blank" rel="noopener noreferrer">{html.escape(company["website"])}</a>
  </footer>

  <script>
    (function () {{
      var searchInput = document.getElementById("searchInput");
      var chips = document.querySelectorAll(".chip");
      var cards = document.querySelectorAll(".card");
      var emptyState = document.getElementById("emptyState");
      var activeSeries = "all";

      function applyFilters() {{
        var q = (searchInput.value || "").trim().toLowerCase();
        var visible = 0;
        cards.forEach(function (card) {{
          var matchesSeries = activeSeries === "all" || card.dataset.series === activeSeries;
          var matchesQuery = !q || (card.dataset.search || "").indexOf(q) !== -1;
          var show = matchesSeries && matchesQuery;
          card.style.display = show ? "" : "none";
          if (show) visible++;
        }});
        emptyState.style.display = visible === 0 ? "block" : "none";
      }}

      searchInput.addEventListener("input", applyFilters);
      chips.forEach(function (chip) {{
        chip.addEventListener("click", function () {{
          chips.forEach(function (c) {{ c.classList.remove("active"); }});
          chip.classList.add("active");
          activeSeries = chip.dataset.series;
          applyFilters();
        }});
      }});

      document.querySelectorAll(".copy-btn").forEach(function (btn) {{
        btn.addEventListener("click", function () {{
          var url = window.location.origin + btn.dataset.path;
          if (navigator.clipboard && navigator.clipboard.writeText) {{
            navigator.clipboard.writeText(url).then(function () {{
              var orig = btn.textContent;
              btn.textContent = "Copied!";
              setTimeout(function () {{ btn.textContent = orig; }}, 1500);
            }});
          }} else {{
            window.prompt("Copy datasheet URL:", url);
          }}
        }});
      }});
    }})();
  </script>
</body>
</html>
"""


def main() -> None:
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    company = data["company"]
    products = data["products"]

    images = {}
    for product in products:
        slug = product["slug"]
        img_uri = encode_image_data_uri(product["image"])
        images[slug] = img_uri

        out_dir = PUBLIC_DIR / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        detail_html = render_detail_page(company, product, img_uri)
        (out_dir / "index.html").write_text(detail_html, encoding="utf-8")
        print(f"Generated public/{slug}/index.html ({len(detail_html.encode('utf-8'))} bytes)")

        if product.get("sheetImage"):
            sheet_uri = encode_image_data_uri(product["sheetImage"])
            img_out_dir = out_dir / "image"
            img_out_dir.mkdir(parents=True, exist_ok=True)
            image_html = render_image_page(company, product, sheet_uri)
            (img_out_dir / "index.html").write_text(image_html, encoding="utf-8")
            print(f"Generated public/{slug}/image/index.html ({len(image_html.encode('utf-8'))} bytes)")

    home_html = render_home_page(company, products, images)
    (PUBLIC_DIR / "index.html").write_text(home_html, encoding="utf-8")
    print(f"Generated public/index.html ({len(home_html.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
