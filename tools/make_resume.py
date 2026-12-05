from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
N=HexColor('#0f1b3d'); B=HexColor('#2563eb'); M=HexColor('#44506b')
s=lambda n,**k: ParagraphStyle(n,fontName=k.pop('f','Helvetica'),textColor=k.pop('c',N),**k)
name=s('n',f='Helvetica-Bold',fontSize=22,leading=26); sub=s('s',fontSize=10.5,leading=14,c=B,f='Helvetica-Bold')
ct=s('c',fontSize=9,leading=13,c=M); h=s('h',f='Helvetica-Bold',fontSize=10.5,leading=14,c=B,spaceBefore=9,spaceAfter=2)
p=s('p',fontSize=9.5,leading=13.2); bl=s('b',fontSize=9.5,leading=13,leftIndent=12,bulletIndent=2)
role=s('r',f='Helvetica-Bold',fontSize=10.5,leading=14)
doc=SimpleDocTemplate('Vikas_Bhosale_Resume.pdf',pagesize=A4,leftMargin=16*mm,rightMargin=16*mm,topMargin=14*mm,bottomMargin=12*mm,title='Vikas Shivaji Bhosale - Resume',author='Vikas Shivaji Bhosale')
L=lambda u,t:f'<link href="{u}" color="#2563eb">{t}</link>'
st=[Paragraph('Vikas Shivaji Bhosale',name),Paragraph('Data Analyst | Data Engineer',sub),Spacer(1,2),
Paragraph('Pune, India &nbsp;|&nbsp; +91 94035 51036 &nbsp;|&nbsp; '+L('mailto:Bhosalev812@gmail.com','Bhosalev812@gmail.com')+' &nbsp;|&nbsp; '+L('https://www.linkedin.com/in/vikasbhosale/','LinkedIn')+' &nbsp;|&nbsp; '+L('https://github.com/VIKASBHOSALE1','GitHub'),ct),
HRFlowable(width='100%',thickness=.8,color=B,spaceBefore=5,spaceAfter=2)]
def H(t): st.append(Paragraph(t.upper(),h))
H('Professional Summary')
st.append(Paragraph('Data Analyst and Databricks Certified Data Engineer (Associate and Professional) working in Data &amp; Analytics for an enterprise energy client. Experienced in SQL development, ETL pipelines and BI dashboard development and optimisation using Tableau and Sigma, with hands-on Azure data engineering projects using Databricks, Azure Data Factory, Delta Lake and PySpark.',p))
H('Skills')
for k,v in [('Ingest &amp; Orchestrate','Azure Data Factory, Spark Structured Streaming'),('Store','ADLS Gen2, Delta Lake, Azure SQL'),('Process &amp; Transform','SQL, Azure Databricks, PySpark, dbt'),('Govern','Unity Catalog'),('Analyse &amp; Visualise','Microsoft Excel, Power BI, Tableau, Sigma')]:
    st.append(Paragraph(f'<b>{k}:</b> {v}',p))
H('Professional Experience')
t=Table([[Paragraph('Associate Software Development Engineer, Data &amp; Analytics',role),Paragraph('Sep 2024 - Jun 2026',s('d',fontSize=9.5,c=M,alignment=2))]],colWidths=[130*mm,None]);t.setStyle(TableStyle([('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]));st.append(t)
st.append(Paragraph('Bridgenext India Private Limited, Pune - for an enterprise energy client',s('co',fontSize=9.5,leading=13,c=M)))
for b in ['SQL development and ETL pipelines for the client\'s reporting and analytics.','BI dashboard development, management and optimisation in Tableau and Sigma.','Day-to-day interaction with business stakeholders to understand reporting needs and deliver dashboards.']:
    st.append(Paragraph(b,bl,bulletText='\u2022'))
H('Projects')
for ti,u,d in [('Excel Retail Sales &amp; Customer Analysis','https://github.com/VIKASBHOSALE1/excel-data-analytics-projects','Cleaned raw retail data in Excel with a cleaning log, then analysed net sales by region, customer, product and order status in a dashboard.'),
('SQL Retail Sales Analysis','https://github.com/VIKASBHOSALE1/SQL-Retail-Sales-Analysis','SQL Server project on a synthetic retail dataset covering KPIs, customer behaviour and product performance using joins, CTEs and window functions.'),
('Healthcare Analytics Platform','https://github.com/VIKASBHOSALE1/healthcare-analytics-platform','Medallion architecture on Azure Databricks, ADF, ADLS Gen2 and Azure SQL with SCD2/SCD1 dimensions and merge-based incremental loads.'),
('Healthcare IoT Pipeline','https://github.com/VIKASBHOSALE1/databricks-healthcare-IoT-pipeline','End-to-end healthcare IoT pipeline using Databricks, Delta Lake, Structured Streaming and medallion architecture.')]:
    st.append(Paragraph(f'<b>{L(u,ti)}</b> - {d}',bl,bulletText='\u2022'))
H('Certifications')
for c in ['Databricks Certified Data Engineer Professional - Credential ID 176859522','Databricks Certified Associate Data Engineer - Credential ID 174471499']:
    st.append(Paragraph(c,bl,bulletText='\u2022'))
doc.build(st)
