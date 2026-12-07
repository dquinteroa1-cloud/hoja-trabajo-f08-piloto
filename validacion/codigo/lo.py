"""Recalcula una plantilla de la V14 con LibreOffice headless y devuelve valores."""
import openpyxl, subprocess, tempfile, os, shutil
SRC = os.environ.get('F08_XLSM', 'HojaTrabajo_F08_V14.xlsm')  # ruta al .xlsm del release
_cache={}
def recalc(sheet, inputs):
    key=None
    wb=openpyxl.load_workbook(SRC)
    ws=wb['PLANT_'+sheet]
    for addr,v in inputs.items():
        ws[addr].value=v
    # dejar solo la hoja de interés para acelerar
    for other in list(wb.sheetnames):
        if other!='PLANT_'+sheet: del wb[other]
    ws.sheet_state='visible'
    d=tempfile.mkdtemp()
    p=os.path.join(d,'in.xlsx'); wb.save(p)
    out=os.path.join(d,'out')
    os.makedirs(out)
    subprocess.run(['soffice','--headless','--calc','--convert-to','xlsx:Calc MS Excel 2007 XML','--outdir',out,p],check=True,capture_output=True,timeout=180)
    wv=openpyxl.load_workbook(os.path.join(out,'in.xlsx'),data_only=True)['PLANT_'+sheet]
    wf=openpyxl.load_workbook(os.path.join(out,'in.xlsx'))['PLANT_'+sheet]
    res={}
    for row in wf.iter_rows():
        for c in row:
            if isinstance(c.value,str) and c.value.startswith('='):
                res[c.coordinate]=wv[c.coordinate].value
    shutil.rmtree(d)
    return res
