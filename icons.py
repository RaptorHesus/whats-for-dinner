# Draws the app icon and splash screens into the Android project (run from repo root).
import glob, os, re
from PIL import Image, ImageDraw
PINK=(249,210,227); RIM=(240,190,212); WHITE=(255,255,255); ROSE=(214,96,148)
GREEN=(76,140,74); YEL=(246,214,120); RED=(168,52,72)
def plate(size, scale=1.0, bg=None):
    S=size*4; im=Image.new('RGBA',(S,S),bg+(255,) if bg else (0,0,0,0)); d=ImageDraw.Draw(im)
    c=S/2; R=S*0.42*scale
    def circ(r,f,cx=c,cy=c): d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=f)
    circ(R,RIM); circ(R*0.82,WHITE); circ(R*0.52,ROSE)
    for (x,y,r,f) in [(-.17,-.14,.075,GREEN),(.16,.12,.06,GREEN),(.08,-.2,.085,YEL),(-.1,.17,.065,RED)]:
        circ(R*r,f,c+R*x,c+R*y)
    return im.resize((size,size),Image.LANCZOS)
def rounded(img,radius):
    m=Image.new('L',img.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,img.size[0]-1,img.size[1]-1],radius,fill=255)
    out=Image.new('RGBA',img.size,(0,0,0,0)); out.paste(img,(0,0),m); return out
res='android/app/src/main/res'
for p in glob.glob(f'{res}/mipmap-*dpi/*.png'):
    w,h=Image.open(p).size; n=os.path.basename(p)
    if 'foreground' in n: im=plate(w,0.62)
    elif 'round' in n:
        full=plate(w,0.95,PINK); m=Image.new('L',(w,w),0); ImageDraw.Draw(m).ellipse([0,0,w-1,w-1],fill=255)
        im=Image.new('RGBA',(w,w),(0,0,0,0)); im.paste(full,(0,0),m)
    else: im=rounded(plate(w,0.95,PINK),int(w*0.18))
    im.save(p)
for p in glob.glob(f'{res}/drawable*/splash.png'):
    w,h=Image.open(p).size; s=int(min(w,h)*0.35)
    im=Image.new('RGBA',(w,h),PINK+(255,)); im.paste(plate(s,1.0),((w-s)//2,(h-s)//2),plate(s,1.0)); im.convert('RGB').save(p)
bgx=f'{res}/values/ic_launcher_background.xml'
if os.path.exists(bgx):
    t=open(bgx).read(); open(bgx,'w').write(re.sub(r'#[0-9A-Fa-f]{6,8}','#F9D2E3',t))
print('icons done')
