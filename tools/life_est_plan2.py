import openpyxl, math, csv
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
F='メイリオ'; th=Side(style='thin',color='999999'); BD=Border(left=th,right=th,top=th,bottom=th)
HEAD=PatternFill('solid',fgColor='1F4E79'); SUB=PatternFill('solid',fgColor='DDEBF7'); IN=PatternFill('solid',fgColor='FFF2CC')
def c(ws,r,col,v,bold=False,fill=None,color=None,align=None,size=10,border=True,fmt=None):
    x=ws.cell(r,col,v); x.font=Font(name=F,size=size,bold=bold,color=color)
    x.alignment=Alignment(wrap_text=True,vertical='center' if align else 'top',horizontal=align)
    if border: x.border=BD
    if fill: x.fill=fill
    if fmt: x.number_format=fmt
    return x
def h(ws,r,text,width): ws.row_dimensions[r].height=max(20,math.ceil(len(text)/(width*0.52))*15+6)
wb=openpyxl.Workbook()
# ---------- 見積
s=wb.active; s.title='お見積り'
for col,w in zip('ABCDEF',[6,34,10,10,10,58]): s.column_dimensions[col].width=w
s.merge_cells('A1:F1'); c(s,1,1,'お見積り(J-Rent 移行 追加分:移行データ定義の全ファイル)',True,size=16,border=False)
c(s,3,1,'ライフコーポレーション 御中',True,size=12,border=False); s.merge_cells('A3:D3')
c(s,3,5,'見積日',border=False); c(s,3,6,'2026年12月3日',border=False)
c(s,4,5,'見積番号',border=False); c(s,4,6,'[見積番号]',border=False)
c(s,5,5,'有効期限',border=False); c(s,5,6,'[有効期限]',border=False)
c(s,6,5,'',border=False); c(s,6,6,'株式会社リュウズシステム',True,border=False)
s.merge_cells('A5:D6'); c(s,5,1,'J-Rent の移行データ定義(2026年12月受領)のうち、5マスタ以外の全ファイル(賃貸契約・管理契約・募集・引落)の移行作業について、下記のとおりお見積りいたします。',border=False)
r=8
for i,t in enumerate(['No','工程','標準','下限','上限','主な作業'],1): c(s,r,i,t,True,HEAD,'FFFFFF','center')
items=[
 ('仕様確定','9.0','6.5','13.5','移行データ定義(22ファイル)と現行データの項目の対応づけ、コード変換表(用途・処理区分・設備・科目 等)の作成、確認事項の調整。5マスタの定義の版の差分(顧客・物件・部屋の追加項目)の反映を含む'),
 ('移行プログラムの作成','12.5','8.5','18.25','賃貸契約(5ファイル)・管理契約(6ファイル)・募集(11ファイル)の CSV 作成。賃貸契約情報は J-Rent の契約履歴・契約計上・契約者情報に展開'),
 ('ファイルごとの検証','9.5','6.5','14.5','本番データでの試行、エラー一覧の作成と補正方針、ファイルごとのサンプル突合'),
 ('全体の検証・照合','3.5','2.5','5.0','件数・金額(賃料・共益費・敷金・管理料)の照合、ファイル間・マスタとのひも付けの確認'),
 ('J-Rent 側の取込テスト対応','2.5','1.5','4.0','取込エラーの調査・修正(1回分)'),
 ('管理','5.5','4.0','8.5','打合せ・進捗報告・課題管理'),
]
r+=1; first=r
for i,(a,b,lo,hi,d) in enumerate(items,1):
    c(s,r,1,i,align='center'); c(s,r,2,a); 
    for col,v in zip((3,4,5),(b,lo,hi)): c(s,r,col,float(v),align='right',fmt='0.0#')
    c(s,r,6,d); h(s,r,d,58); r+=1
c(s,r,1,''); c(s,r,2,'合計(人日)',True,SUB)
for col,L in zip((3,4,5),'CDE'): c(s,r,col,f'=SUM({L}{first}:{L}{r-1})',True,SUB,align='right',fmt='0.0#')
c(s,r,6,'',fill=SUB); tot=r; r+=2
c(s,r,2,'単価(円/人日)',True); c(s,r,3,None,fill=IN,align='right',fmt='#,##0'); s.merge_cells(start_row=r,start_column=4,end_row=r,end_column=6); c(s,r,4,'← 単価を入れると金額が計算されます(税抜)',border=False); pr=r; r+=1
c(s,r,2,'金額(税抜・標準)',True,SUB)
c(s,r,3,f'=IF(C{pr}="","",C{tot}*C{pr})',True,SUB,align='right',fmt='#,##0'); s.merge_cells(start_row=r,start_column=4,end_row=r,end_column=6); c(s,r,4,f'=IF(C{pr}="","","幅: "&TEXT(D{tot}*C{pr},"#,##0")&" 〜 "&TEXT(E{tot}*C{pr},"#,##0")&" 円")',border=False); r+=2
notes=['・既にご提示の5マスタ(業者・オーナー・顧客・物件・部屋)の移行のお見積り 26.5人日(18〜40人日)とは別に、追加となる分です。合わせた全体は 69人日(47.5〜103.75人日)です。',
'・リハーサルと本番移行の当日作業は、5マスタの移行と一緒に行う前提です(移行するファイルが増えた分の検証は上に含みます)。',
'・幅が出る主な要因は、本番データのエラー件数、J-Rent 側の取込テストの回数、「調整中」「作業中」の定義(物件・部屋マスタ、物件契約情報)の確定内容です。試行の結果を見て、必要に応じてお見積りを見直します。',
'・業務部門様側の作業(確認事項へのご回答、エラーデータの修正)は含みません。目安は 8〜12人日です。']
for t in notes:
    s.merge_cells(start_row=r,start_column=1,end_row=r,end_column=6); c(s,r,1,t,border=False); h(s,r,t,120); r+=1
# ---------- 対象
t=wb.create_sheet('対象のデータ')
for col,w in zip('ABCDE',[34,10,10,12,60]): t.column_dimensions[col].width=w
for i,x in enumerate(['移行データ定義(ファイル)','項目数','必須','コード項目','備考'],1): c(t,1,i,x,True,HEAD,'FFFFFF','center')
import csv as _c
data=[]
for folder,name,n,req,code in _c.reader(open('/home/user/mypro/tools/life_layout_summary.tsv',encoding='utf-8'),delimiter='\t'):
    g=folder[3:]
    if g=='基本情報':
        if name.startswith(('02_02','03_01','04_01')): data.append(('(参考)'+(name[:5]+' '+name[6:]),int(n),int(req),int(code),'5マスタ(既見積)の定義の版の差分(追加項目)の反映'))
        continue
    data.append(((name[:5]+' '+name[6:]),int(n),int(req),int(code),g+('・「作業中」の版' if '作業中' in name else '')))
for j,row in enumerate(data,2):
    for i,v in enumerate(row,1): c(t,j,i,v,align='right' if i in (2,3,4) else None)
# ---------- 前提
p=wb.create_sheet('前提・確認事項')
p.column_dimensions['A'].width=14; p.column_dimensions['B'].width=100
rows=[('前提','移行の対象は、移行時点で入居中の賃貸契約です。退去済み・解約済みの契約、請求・入金・滞納の履歴は含みません。'),
('前提','J-Rent の移行データ定義書(2026年12月受領版)に沿って、現行システムのデータから CSV を作成します。'),
('前提','コード変換表は、J-Rent のコード一覧のご提供を前提に当社で作成します。'),
('前提','データの誤り(住所・カナ・口座 等)の修正は業務部門様で行っていただきます(当社はエラー一覧を作成します)。'),
('含まない','画像・添付ファイル、J-Rent 側の作業費用'),
('ご確認','契約料金・敷金は、どの月の時点の金額・残高を移行するか(移行の基準日)'),
('ご確認','口座振替の金融機関・支店コード、ゆうちょ銀行の口座の扱い(5マスタのご確認事項と共通)'),
('ご確認','物件マスタ・部屋マスタの「調整中」の定義の確定時期'),
('ご確認','物件契約情報(管理契約)の「作業中」の定義の確定時期'),
('ご確認','路線・周辺施設・鍵: 現行システムに対応するデータが無い場合、空で出力するか移行の対象外とするか'),
('ご確認','管理料: 現行の管理手数料の持ち方(部屋ごと・科目ごと)と J-Rent の管理料パターンの対応'),
('ご確認','部屋設備・募集設備・物件科目: J-Rent のコード一覧のご提供')]
for i,x in enumerate(['区分','内容'],1): c(p,1,i,x,True,HEAD,'FFFFFF','center')
for j,(a,b) in enumerate(rows,2): c(p,j,1,a); c(p,j,2,b); h(p,j,b,100)
for ws in wb:
    ws.page_setup.orientation='landscape'; ws.page_setup.paperSize=9; ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0
wb.save('/home/user/mypro/deliverables/ライフ_JRent移行_お見積り_案2_20261203.xlsx')
