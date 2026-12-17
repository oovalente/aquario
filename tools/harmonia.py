"""Valida o comparador e a leitura das caudas claras da Etapa 2.2.7."""
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='chrome')
    p=b.new_page()
    errors=[]
    p.on("pageerror",lambda e: errors.append(str(e)))
    p.goto('http://127.0.0.1:8765/comparacao.html')
    p.wait_for_function('document.querySelectorAll("figure img").length===55 && [...document.querySelectorAll("figure img")].every(i=>i.naturalWidth)', timeout=30000)
    for mode,count in [('anatomia',45),('pigmento',18),('sanke',9),('ogon',9),('platinum',9),('conjunto',55)]:
        p.select_option('#etapa',mode)
        p.wait_for_function(f'document.querySelectorAll("figure img").length==={count} && [...document.querySelectorAll("figure img")].every(i=>i.naturalWidth)',timeout=30000)
        for w in [390,768,1120,1440]:
            p.set_viewport_size(dict(width=w,height=850))
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
            p.locator('figure button').last.click()
            assert p.locator('dialog').is_visible()
            p.keyboard.press('Escape')
        print(mode,count,'OK')
    for fundo in ['branco','jade']:
        p.select_option('#fundo',fundo)
        for pose in ['reta','curva']:
            p.select_option('#pose',pose)
            p.wait_for_function('[...document.querySelectorAll(".fila img")].every(i=>i.naturalWidth)')
            assert all(fundo+'-'+pose in i for i in p.locator('.fila img').evaluate_all('els=>els.map(i=>i.src)'))
            if fundo == 'branco' and pose == 'reta':
                # Distância ao branco no lado esquerdo da cauda, evitando o centro da sombra.
                contrast=p.locator('.fila img').evaluate_all("""images => images.map((image,index)=>{
                        const canvas=document.createElement('canvas')
                        canvas.width=image.naturalWidth
                        canvas.height=image.naturalHeight
                        const ctx=canvas.getContext('2d')
                        ctx.drawImage(image,0,0)
                        const y=[140,143,138,143,151][index%5]
                        const data=ctx.getImageData(76,y,12,9).data
                        let delta=0
                        for(let i=0;i<data.length;i+=4)
                                delta+=255-(0.299*data[i]+0.587*data[i+1]+0.114*data[i+2])
                        return delta/108
                })""")
                for i in [0,1,2,4]:
                    print(i+1,round(contrast[i],1),round(contrast[i+5],1))
                    assert contrast[i+5]>contrast[i]
    p.check('#anonimo')
    assert not p.locator('#perfis').is_visible()
    p.locator('.fila button').first.click()
    assert 'Kohaku' not in p.locator('dialog img').get_attribute('alt')
    p.keyboard.press('Escape')
    p.uncheck('#anonimo')
    assert p.locator('#perfis').is_visible()
    assert not errors, errors
