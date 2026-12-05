import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, pandas as pd, textwrap, io, base64, re, warnings
from PIL import Image
warnings.filterwarnings('ignore')
BG='#f8faff';PN='#ffffff';Y='#2563eb';BL='#60a5fa';GR='#6b7794';W='#0f1b3d'
plt.rcParams.update({'figure.facecolor':BG,'axes.facecolor':PN,'text.color':W,'axes.labelcolor':GR,'xtick.color':GR,'ytick.color':GR,'axes.edgecolor':'#dbe4f5','font.size':11})
def st(ax,t):
    ax.set_title(t,color=Y,fontsize=12,loc='left',fontweight='bold')
    for s in ('top','right'): ax.spines[s].set_visible(False)
def kpis(fig,items,top=0.78):
    n=len(items)
    for i,(l,v) in enumerate(items):
        x=0.04+i*(0.92/n); w=0.92/n-0.015
        fig.patches.append(plt.Rectangle((x,top-0.02),w,0.11,transform=fig.transFigure,fc=PN,ec=Y,lw=1.5))
        fig.text(x+w/2,top+0.065,v,ha='center',va='center',fontsize=20,fontweight='bold',color=Y)
        fig.text(x+w/2,top+0.01,l,ha='center',va='center',fontsize=10,color=GR)
def save(fig,p):
    b=io.BytesIO(); fig.savefig(b,format='png',dpi=100); plt.close(fig)
    Image.open(b).convert('RGB').save(p,'JPEG',quality=82)
# 1 retail dashboard (values from the workbook's Analysis sheet)
f=plt.figure(figsize=(16,10)); f.text(.04,.965,'Retail Sales & Customer Analysis - Dashboard',fontsize=22,fontweight='bold',color=W,va='center')
kpis(f,[('Total Orders','15'),('Completed Orders','11'),('Total Net Sales','₹19,950'),('Avg Net Sales / Completed Order','₹1,814')])
g=f.add_gridspec(2,2,left=.14,right=.97,bottom=.07,top=.68,hspace=.45,wspace=.25)
a=f.add_subplot(g[0,0]);a.bar(['West','South','North'],[14050,5000,900],color=[Y,BL,GR]);st(a,'Net sales by region (₹)')
a=f.add_subplot(g[0,1]);a.barh(['Missing-Review','Pending','Returned','Cancelled','Completed'],[1,1,1,1,11],color=Y);st(a,'Orders by status')
a=f.add_subplot(g[1,0]);a.barh(['Amit Sharma','Manish Rao','Rohan Joshi','Priya Patil','Rahul Kumar'],[2200,2500,2500,2700,5850],color=BL);st(a,'Top 5 customers by net sales (₹)')
a=f.add_subplot(g[1,1]);a.bar(['Accessories','Electronics'],[9550,10400],color=[Y,BL]);st(a,'Net sales by category (₹)')
save(f,'d1.jpg')
# 2 practice workbook tiles
import openpyxl
wb=openpyxl.load_workbook('practice.xlsx')
f=plt.figure(figsize=(16,10));f.text(.04,.93,'Excel Practice Workbook - sheets',fontsize=22,fontweight='bold',va='center')
ds={'Learnings':'Notes and key learnings','01_Text_Functions':'Text cleanup functions','02_Statistical_Functions':'Statistical functions','Data Validatation':'Data validation and lookups','Shortcuts':'Excel keyboard shortcuts'}
for i,s in enumerate(['Learnings','01_Text_Functions','02_Statistical_Functions','Data Validatation','Shortcuts']):
    ws=wb[s];r,c=i//3,i%3;x=.04+c*.32;y=.55-r*.38
    f.patches.append(plt.Rectangle((x,y),.30,.3,transform=f.transFigure,fc=PN,ec=Y,lw=1.5))
    f.text(x+.15,y+.21,s.replace('Validatation','Validation'),ha='center',fontsize=16,fontweight='bold',color=Y)
    f.text(x+.15,y+.13,ds[s],ha='center',fontsize=12,color=W);f.text(x+.15,y+.06,f'{ws.max_row} rows x {ws.max_column} columns',ha='center',fontsize=10,color=GR)
save(f,'d2.jpg')
# 3 SQL dataset charts
c=pd.read_csv('customers.csv');o=pd.read_csv('orders.csv');p=pd.read_csv('products.csv')
f=plt.figure(figsize=(16,10));f.text(.04,.965,'SQL Retail Sales Analysis - dataset overview',fontsize=22,fontweight='bold',va='center')
kpis(f,[('Orders',f'{len(o)}'),('Completed Orders',f"{(o.OrderStatus=='Completed').sum()}"),('Customers',f'{len(c)}'),('Products',f'{len(p)}')])
g=f.add_gridspec(2,2,left=.14,right=.97,bottom=.07,top=.68,hspace=.5,wspace=.25)
a=f.add_subplot(g[0,0]);v=o.OrderStatus.value_counts();a.barh(v.index[::-1],v.values[::-1],color=Y);st(a,'Orders by status')
a=f.add_subplot(g[0,1]);v=o.SalesChannel.value_counts();a.bar(v.index,v.values,color=BL);st(a,'Orders by sales channel')
a=f.add_subplot(g[1,0]);v=c.City.value_counts().head(6);a.barh(v.index[::-1],v.values[::-1],color=BL);st(a,'Customers by city')
a=f.add_subplot(g[1,1]);v=p.groupby('Category').UnitPrice.mean();a.bar(v.index,v.values,color=Y);st(a,'Average unit price by category (₹)')
save(f,'d3.jpg')
# diagrams
def diag(title,steps,sub,p):
    f=plt.figure(figsize=(16,10));f.text(.04,.9,title,fontsize=22,fontweight='bold',va='center');f.text(.04,.84,sub,fontsize=13,color=GR)
    n=len(steps);w=.9/n
    for i,(h,d,col) in enumerate(steps):
        x=.05+i*w;f.patches.append(plt.Rectangle((x,.38),w-.03,.28,transform=f.transFigure,fc=PN,ec=col,lw=2.5))
        f.text(x+(w-.03)/2,.58,h,ha='center',fontsize=16,fontweight='bold',color=col);f.text(x+(w-.03)/2,.47,'\n'.join(textwrap.wrap(d,16)),ha='center',va='center',fontsize=11)
        if i<n-1:f.text(x+w-.025,.52,'➜',fontsize=22,color=Y,ha='center',va='center')
    save(f,p)
diag('Healthcare Analytics Platform',[('Sources','Hospital operations data',GR),('ADF','Orchestrated ingestion',BL),('Bronze','Raw data in ADLS Gen2','#cd7f32'),('Silver','Cleaned, SCD2 / SCD1 dimensions','#c0c0c0'),('Gold','Analytics-ready tables',Y),('Azure SQL','Serving layer',BL)],'Medallion architecture on Azure Databricks, ADF, ADLS Gen2 and Azure SQL','d4.jpg')
diag('Healthcare IoT Pipeline',[('IoT data','Healthcare device readings',GR),('Streaming','Spark Structured Streaming',BL),('Bronze','Raw Delta tables','#cd7f32'),('Silver','Cleaned Delta tables','#c0c0c0'),('Gold','Analytics-ready Delta tables',Y)],'Databricks, Delta Lake, Structured Streaming and Medallion architecture','d5.jpg')
# banners
def banner(n,title,tools,img,p):
    f=plt.figure(figsize=(14,4.9));ax=f.add_axes([0,0,.4,1]);ax.axis('off');ax.set_facecolor('#0f1b3d')
    f.patches.append(plt.Rectangle((0,0),.4,1,transform=f.transFigure,fc='#0f1b3d'))
    f.patches.append(plt.Rectangle((.03,.3),.34,.42,transform=f.transFigure,fc='#2563eb'))
    f.text(.2,.51,'\n'.join(textwrap.wrap(title.upper(),20)),ha='center',va='center',fontsize=17,fontweight='bold',color='#ffffff')
    f.text(.03,.15,'DATA ANALYTICS PORTFOLIO | VIKAS BHOSALE',fontsize=8.5,color='#ffffff',fontweight='bold')
    f.text(.03,.88,tools,fontsize=10,color='#93c5fd')
    ax2=f.add_axes([.4,0,.6,1]);ax2.axis('off')
    if img: ax2.imshow(Image.open(img));
    else:
        ax2.set_facecolor(BG);f.patches.append(plt.Rectangle((.4,0),.6,1,transform=f.transFigure,fc=BG))
        f.text(.7,.5,'\n'.join(textwrap.wrap(tools,30)),ha='center',va='center',fontsize=20,color=Y,fontweight='bold')
    save(f,p)
B=[(1,'Excel Retail Sales & Customer Analysis','EXCEL','d1.jpg'),(2,'Excel Practice Workbook','EXCEL','d2.jpg'),(3,'SQL Retail Sales Analysis','SQL SERVER','d3.jpg'),(4,'Healthcare Analytics Platform','AZURE DATABRICKS | ADF | ADLS GEN2','d4.jpg'),(5,'Healthcare IoT Pipeline','DATABRICKS | DELTA LAKE | STREAMING','d5.jpg'),(6,'Uber Real-Time Data Pipeline','SPARK STREAMING | DATA ENGINEERING',None),(7,'ADF Incremental Pipeline','AZURE DATA FACTORY | ETL',None),(8,'Investment Opportunity Analysis','DATA ANALYTICS',None)]
for n,t,tl,im in B: banner(n,t,tl,im,f'b{n}.jpg')
import os;print({k:os.path.getsize(k)//1024 for k in sorted(os.listdir('.')) if k.endswith('.jpg')})
