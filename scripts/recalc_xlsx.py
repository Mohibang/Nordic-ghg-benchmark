import subprocess,time,sys,os,uno
from com.sun.star.beans import PropertyValue
src,dst=sys.argv[1],sys.argv[2]
p=subprocess.Popen(["soffice","--headless","--invisible","--norestore",'--accept=socket,host=localhost,port=2003;urp;'])
for _ in range(40):
    try:
        lc=uno.getComponentContext(); r=lc.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver",lc)
        ctx=r.resolve("uno:socket,host=localhost,port=2003;urp;StarOffice.ComponentContext"); break
    except Exception: time.sleep(0.5)
desk=ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop",ctx)
def pv(n,v): x=PropertyValue(); x.Name=n; x.Value=v; return x
doc=desk.loadComponentFromURL(uno.systemPathToFileUrl(os.path.abspath(src)),"_blank",0,(pv("Hidden",True),))
doc.calculateAll()
doc.storeToURL(uno.systemPathToFileUrl(os.path.abspath(dst)),(pv("FilterName","Calc MS Excel 2007 XML"),))
doc.close(True); p.terminate(); print("ok")
