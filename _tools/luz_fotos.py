import numpy as np
from PIL import Image, ImageFilter, ImageOps
def edit(im, strength=1.0, wb=0.6, sat=1.1):
    a=np.asarray(ImageOps.exif_transpose(im).convert('RGB')).astype(np.float32)/255
    lin=a**2.2
    Y=0.2126*lin[...,0]+0.7152*lin[...,1]+0.0722*lin[...,2]
    mid=float(np.median(Y**(1/2.2))); k=float(np.clip((0.62-mid)/0.25,0,1))*strength
    h,w=Y.shape
    small=Image.fromarray((Y**(1/2.2)*255).astype(np.uint8)).resize((w//8,h//8)).filter(ImageFilter.GaussianBlur(8))
    blur=np.asarray(small.resize((w,h),Image.BILINEAR),np.float32)/255
    gain=(1+0.8*k)*(1+(0.6+1.8*k)*np.clip(0.6-blur,0,1)**1.3)
    g=lin*gain[...,None]; g=g/(1+0.35*g)*1.35
    # white balance from bright-ish neutral pixels
    Lg=(g[...,0]+g[...,1]+g[...,2])/3; m=g[(Lg>np.percentile(Lg,60))&(Lg<np.percentile(Lg,97))].mean(0)
    g=g*(m.mean()/m)**wb
    g=np.clip(g,0,1)**(1/2.2); g=0.5+(g-0.5)*1.07
    L=(0.2126*g[...,0]+0.7152*g[...,1]+0.0722*g[...,2])[...,None]; g=L+(g-L)*sat
    return Image.fromarray((np.clip(g,0,1)*255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(2,45,3)), mid

# Uso: python3 _tools/luz_fotos.py <pasta_origem> <pasta_destino> [força 1.0]
if __name__=='__main__':
    import sys,os
    src,dst=sys.argv[1],sys.argv[2]; s=float(sys.argv[3]) if len(sys.argv)>3 else 1.0
    os.makedirs(dst,exist_ok=True)
    for f in sorted(os.listdir(src)):
        if f.lower().endswith(('.jpg','.jpeg')):
            o,m=edit(Image.open(os.path.join(src,f)),s); o.save(os.path.join(dst,f),quality=92); print(f,round(m,2))
