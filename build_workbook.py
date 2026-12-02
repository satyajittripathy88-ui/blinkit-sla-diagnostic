import csv
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter
p=Path(__file__).resolve().parent; w=Workbook(); fm=w.active; fm.title='Focus Minutes'
for name,fn in [('Focus Minutes','focus_delivery_minutes.csv'),('Cells','cluster_band_cells.csv')]:
 s=w[name] if name in w.sheetnames else w.create_sheet(name)
 with (p/fn).open(newline='',encoding='utf-8') as f:
  for row in csv.reader(f): s.append(row)
 s.freeze_panes='A2'; s.auto_filter.ref=s.dimensions
 for x in s[1]: x.font=Font(bold=True,color='FFFFFF'); x.fill=PatternFill('solid',fgColor='243B53')
blocks={}
for r in range(2,fm.max_row+1):
 label=f'{fm.cell(r,3).value} - {fm.cell(r,4).value}'; blocks.setdefault(label,[r,r])[1]=r
s=w.create_sheet('Cell Stats'); heads=['cell_label','n','mean','median','min','max','sd','standard_error','margin_of_error','ci_low','ci_high','mean_minus_median','p_within_10','p_over_10','p_strictly_under_10','boundary_gap_pts','Matches Part B?']; s.append(heads)
for i,label in enumerate(['Andheri - Evening','Whitefield - Lunch','Thane - Morning'],2):
 a,b=blocks[label]; rg=f\"'Focus Minutes'!$E${a}:$E${b}\"; s.cell(i,1,label)
 fs={2:f'=COUNT({rg})',3:f'=AVERAGE({rg})',4:f'=MEDIAN({rg})',5:f'=MIN({rg})',6:f'=MAX({rg})',7:f'=STDEV({rg})',8:f'=G{i}/SQRT(B{i})',9:f'=1.96*H{i}',10:f'=C{i}-I{i}',11:f'=C{i}+I{i}',12:f'=C{i}-D{i}',13:f'=COUNTIF({rg},\"<=10\")/COUNT({rg})',14:f'=1-M{i}',15:f'=COUNTIF({rg},\"<10\")/COUNT({rg})',16:f'=(M{i}-O{i})*100',17:f'=IF(ROUND(M{i}*100,2)=XLOOKUP(A{i},Cells!$D:$D,Cells!$G:$G),\"Yes\",\"No\")'}
 for col,formula in fs.items(): s.cell(i,col,formula)
for x in s[1]: x.font=Font(bold=True,color='FFFFFF'); x.fill=PatternFill('solid',fgColor='243B53')
h=w.create_sheet('Heat Table'); h.append(['cluster','Morning','Lunch','Afternoon','Evening'])
for rr,cl in enumerate(['Andheri','Powai','Thane','Koramangala','Whitefield','Indiranagar'],2):
 h.cell(rr,1,cl)
 for cc,band in enumerate(['Morning','Lunch','Afternoon','Evening'],2): h.cell(rr,cc,f'=SUMIFS(Cells!$G:$G,Cells!$B:$B,$A{rr},Cells!$C:$C,{get_column_letter(cc)}$1)')
h['A9']='Cells below 60'; h['B9']='=COUNTIF(B2:E7,\"<60\")'; h['A10']='Cells below 80'; h['B10']='=COUNTIF(B2:E7,\"<80\")'
h.conditional_formatting.add('B2:E7',CellIsRule(operator='lessThan',formula=['60'],fill=PatternFill('solid',fgColor='F4CCCC')))
h.conditional_formatting.add('B2:E7',CellIsRule(operator='between',formula=['60','79.999'],fill=PatternFill('solid',fgColor='FCE5CD')))
w.calculation.fullCalcOnLoad=True; w.calculation.forceFullCalc=True; w.calculation.calcMode='auto'; w.save(p/'blinkit_sla_analysis.xlsx')