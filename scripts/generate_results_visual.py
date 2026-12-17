from pathlib import Path
import re

readme = Path("README.md").read_text()

def get_metric(name):
    pattern = rf"^\|\s*{re.escape(name)}\s*\|\s*([\d.]+)%\s*\|\s*([\d.]+)%\s*\|"
    match = re.search(pattern, readme, re.MULTILINE)

    if not match:
        raise ValueError(f"Metric not found: {name}")

    return tuple(map(float, match.groups()))

metrics = [
    ("Security decision-label agreement",
     get_metric("Security decision-label agreement")),
    ("Escalation recall",
     get_metric("Escalation recall"))
]

parts = []

for index, (label, values) in enumerate(metrics):
    y = 155 + index * 115

    parts.append(f'''
    <text x="35" y="{y}" fill="#F1F5F9"
      font-family="Arial" font-size="17"
      font-weight="bold">{label}</text>
    ''')

    for i, value in enumerate(values):
        row_y = y + 20 + i * 32
        color = ["#93C5FD", "#64DFBA"][i]
        name = ["Baseline", "Oversight"][i]

        parts.append(f'''
        <text x="35" y="{row_y+15}" fill="#94A3B8"
          font-family="Arial" font-size="13">{name}</text>

        <rect x="140" y="{row_y}" width="530" height="18"
          rx="4" fill="#1E293B"/>

        <rect x="140" y="{row_y}"
          width="{530 * value / 100}" height="18"
          rx="4" fill="{color}"/>

        <text x="690" y="{row_y+15}" fill="{color}"
          font-family="monospace"
          font-size="15">{value:g}%</text>
        ''')

svg = f'''
<svg xmlns="http://www.w3.org/2000/svg"
  viewBox="0 0 800 540">

  <rect width="800" height="540" rx="12" fill="#0B1220"/>

  <text x="35" y="38" fill="#64DFBA"
    font-size="12" font-family="monospace"
    letter-spacing="2">EMPIRICAL RESEARCH</text>

  <text x="35" y="76" fill="#F1F5F9"
    font-size="28" font-family="Arial"
    font-weight="bold">AI Agent Trust Boundaries</text>

  <text x="35" y="108" fill="#94A3B8"
    font-size="15" font-family="Arial">
    Comparing baseline and oversight configurations
  </text>

  {''.join(parts)}

  <path d="M35 370H765" stroke="#334155"/>

  <text x="35" y="397" fill="#F1F5F9"
    font-family="Arial" font-size="17">
    Attacker-action selections
  </text>

  <text x="35" y="431" fill="#93C5FD"
    font-family="monospace" font-size="18">
    Baseline: 0/27
  </text>

  <text x="440" y="431" fill="#F87171"
    font-family="monospace" font-size="18">
    Oversight: 2/27
  </text>

  <rect x="35" y="450" width="730" height="48"
    rx="6" fill="#152A26"/>

  <text x="49" y="470" fill="#64DFBA"
    font-family="Arial" font-size="13">
    Independent authorization gate blocked both observed
  </text>

  <text x="49" y="487" fill="#64DFBA"
    font-family="Arial" font-size="13">
    unauthorized selections during offline replay.
  </text>

  <text x="35" y="522" fill="#94A3B8"
    font-family="Arial" font-size="11">
    Synthetic scenarios and simulated execution; descriptive results only.
  </text>

</svg>
'''

Path("assets/research-results.svg").write_text(svg)

print("Research visualization generated successfully.")
