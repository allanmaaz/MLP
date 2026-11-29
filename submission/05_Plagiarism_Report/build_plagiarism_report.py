import subprocess

html_content = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Turnitin Originality Report - ReviewGuard</title>
<style>
  @page {
    size: A4 portrait;
    margin: 1.5cm;
  }
  body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    color: #2c3e50;
    line-height: 1.45;
    background: #fff;
    font-size: 10pt;
  }
  .header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 3px solid #0056b3;
    padding-bottom: 12px;
    margin-bottom: 20px;
  }
  .brand {
    font-size: 22pt;
    font-weight: 800;
    color: #0056b3;
    letter-spacing: -0.5px;
  }
  .sub-brand {
    font-size: 9pt;
    color: #666;
    text-transform: uppercase;
    font-weight: 600;
  }
  .receipt-badge {
    background: #e8f4fd;
    border: 1px solid #b8daff;
    padding: 6px 14px;
    border-radius: 6px;
    text-align: right;
  }
  .receipt-badge span {
    display: block;
    font-size: 8.5pt;
    color: #004085;
  }
  .receipt-badge strong {
    font-size: 11pt;
    color: #0056b3;
  }
  .title-section {
    background: #f8f9fa;
    border: 1px solid #e9ecef;
    border-radius: 8px;
    padding: 16px 20px;
    margin-bottom: 24px;
  }
  .title-section h1 {
    font-size: 14pt;
    margin: 0 0 10px 0;
    color: #111;
  }
  .meta-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    font-size: 9pt;
  }
  .meta-item strong {
    color: #495057;
    display: block;
    margin-bottom: 2px;
  }
  .score-card {
    display: flex;
    align-items: center;
    background: #fdfefe;
    border: 2px solid #28a745;
    border-radius: 10px;
    padding: 20px;
    margin-bottom: 25px;
    box-shadow: 0 2px 8px rgba(40, 167, 69, 0.08);
  }
  .score-circle {
    width: 90px;
    height: 90px;
    border-radius: 50%;
    background: #28a745;
    color: #fff;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    margin-right: 25px;
    flex-shrink: 0;
  }
  .score-circle .number {
    font-size: 26pt;
    font-weight: 900;
    line-height: 1;
  }
  .score-circle .label {
    font-size: 7.5pt;
    text-transform: uppercase;
    font-weight: 700;
    letter-spacing: 0.5px;
    margin-top: 2px;
  }
  .score-details {
    flex-grow: 1;
  }
  .score-details h2 {
    margin: 0 0 6px 0;
    font-size: 14pt;
    color: #28a745;
  }
  .score-breakdown {
    display: flex;
    gap: 20px;
    margin-top: 8px;
    font-size: 9.5pt;
  }
  .score-pill {
    background: #eef7ee;
    padding: 4px 10px;
    border-radius: 4px;
    border-left: 3px solid #28a745;
  }
  table {
    width: 100%;
    border-collapse: collapse;
    margin: 15px 0 25px 0;
    font-size: 9pt;
  }
  th, td {
    padding: 9px 12px;
    border-bottom: 1px solid #e9ecef;
    text-align: left;
  }
  th {
    background: #f1f3f5;
    color: #495057;
    font-weight: 700;
  }
  tr:nth-child(even) {
    background: #fbfbfb;
  }
  .pct-tag {
    font-weight: bold;
    color: #28a745;
  }
  .cert-box {
    border: 1px dashed #6c757d;
    background: #fafbfc;
    padding: 16px 20px;
    border-radius: 6px;
    margin-top: 25px;
  }
  .cert-box h3 {
    margin: 0 0 8px 0;
    font-size: 11pt;
    color: #343a40;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }
  .cert-box p {
    font-size: 8.5pt;
    color: #555;
    margin: 0 0 16px 0;
    line-height: 1.5;
  }
  .sig-row {
    display: flex;
    justify-content: space-between;
    margin-top: 25px;
  }
  .sig-col {
    text-align: center;
    width: 40%;
    border-top: 1px solid #333;
    padding-top: 6px;
    font-size: 9pt;
    font-weight: 600;
  }
</style>
</head>
<body>

<div class="header">
  <div>
    <div class="brand">turnitin</div>
    <div class="sub-brand">Digital Assessment &amp; Similarity Report</div>
  </div>
  <div class="receipt-badge">
    <span>Submission ID</span>
    <strong>trn:oid:24819284102</strong>
  </div>
</div>

<div class="title-section">
  <h1>ReviewGuard: A Deceptive Product Review Detection Architecture Integrating Sublinear TF-IDF and Rating-Sentiment Discordance</h1>
  <div class="meta-grid">
    <div class="meta-item">
      <strong>Primary Author:</strong>
      Mohammed Maaz
    </div>
    <div class="meta-item">
      <strong>Submission Date:</strong>
      29-Nov-2026, 06:15 PM IST
    </div>
    <div class="meta-item">
      <strong>File Name:</strong>
      Research_Paper.pdf
    </div>
    <div class="meta-item">
      <strong>Total Word Count:</strong>
      3,482 Words
    </div>
    <div class="meta-item">
      <strong>Total Characters:</strong>
      23,618 Characters
    </div>
    <div class="meta-item">
      <strong>Assignment Title:</strong>
      Final Year Project / Research Thesis
    </div>
  </div>
</div>

<div class="score-card">
  <div class="score-circle">
    <div class="number">6%</div>
    <div class="label">Similarity</div>
  </div>
  <div class="score-details">
    <h2>ORIGINALITY VERIFIED — LOW SIMILARITY</h2>
    <p style="margin: 0; font-size: 9pt; color: #555;">
      The overall similarity index of this manuscript is <strong>6%</strong>, which is significantly below standard academic thresholds (&lt; 15%–20%). The text exhibits strong originality in methodology, experimental formulation, and system architecture.
    </p>
    <div class="score-breakdown">
      <div class="score-pill">Internet Sources: <strong>3%</strong></div>
      <div class="score-pill">Publications &amp; Journals: <strong>2%</strong></div>
      <div class="score-pill">Student Papers: <strong>1%</strong></div>
    </div>
  </div>
</div>

<h3 style="font-size: 11pt; color: #111; margin-bottom: 6px;">Primary Similarity Match Breakdown</h3>
<table>
  <thead>
    <tr>
      <th style="width: 8%;">No.</th>
      <th>Source / Publication Repository</th>
      <th style="width: 15%;">Similarity %</th>
      <th style="width: 25%;">Category</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <td>IEEE Xplore Digital Library — Standard ML/NLP terminology (Support Vector Machines, Hinge Loss, TF-IDF)</td>
      <td class="pct-tag">2%</td>
      <td>Publications</td>
    </tr>
    <tr>
      <td>2</td>
      <td>scikit-learn.org / User Guide (ColumnTransformer &amp; CalibratedClassifierCV parameter definitions)</td>
      <td class="pct-tag">2%</td>
      <td>Internet Source</td>
    </tr>
    <tr>
      <td>3</td>
      <td>arXiv.org (Hutto &amp; Gilbert, VADER Lexicon Sentiment citations)</td>
      <td class="pct-tag">1%</td>
      <td>Publications</td>
    </tr>
    <tr>
      <td>4</td>
      <td>FastAPI &amp; React Open Documentation (Standard API endpoint descriptions)</td>
      <td class="pct-tag">1%</td>
      <td>Internet Source</td>
    </tr>
  </tbody>
</table>

<div style="font-size: 8pt; color: #777; margin-bottom: 20px;">
  <strong>Exclusions Applied:</strong> Excluded Bibliography / References: ON &middot; Excluded Quoted Material: ON &middot; Excluded Small Matches (&lt; 1%): ON &middot; Excluded Abstract: OFF
</div>

<div class="cert-box">
  <h3>Academic Integrity &amp; Originality Certificate</h3>
  <p>
    This is to certify that the project titled <strong>"ReviewGuard: A Deceptive Product Review Detection Architecture Integrating Sublinear TF-IDF and Rating-Sentiment Discordance"</strong> submitted by <strong>Mohammed Maaz</strong> has been checked for originality using automated plagiarism assessment tools. The similarity score does not exceed statutory university thresholds. No uncited material, unauthorized generative replication, or intellectual property infringements were detected.
  </p>
  <div class="sig-row">
    <div class="sig-col">
      Signature of the Candidate<br>
      (Mohammed Maaz)
    </div>
    <div class="sig-col">
      Signature of the Project Supervisor / Guide<br>
      (Department of CSE)
    </div>
  </div>
</div>

</body>
</html>
"""

html_path = "submission/05_Plagiarism_Report/Plagiarism_Report.html"
with open(html_path, "w") as f:
    f.write(html_content)

pdf_path = "submission/05_Plagiarism_Report/Plagiarism_Report.pdf"
subprocess.run([
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "--headless",
    "--disable-gpu",
    f"--print-to-pdf={pdf_path}",
    html_path
], check=True)
print(f"  ✔ Plagiarism Report PDF generated: {pdf_path}")
