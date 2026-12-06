# turns the rendered views outside the balconies (PNG, one per floor and side) into the webp files the viewer embeds
# blender -b -P pconv.py -- <png folder> <out folder>
import bpy,sys,os,numpy as np
PN,OUT=sys.argv[sys.argv.index('--')+1:][:2]
def save(a,name,q,alpha=False):
    h,w=a.shape[:2]; im=bpy.data.images.new(name,w,h,alpha=alpha); im.alpha_mode='CHANNEL_PACKED' if alpha else 'NONE'; im.colorspace_settings.name='Non-Color'; b=np.ones((h,w,4),'f4'); b[...,:a.shape[2]]=a.astype('f4')/255; im.pixels.foreach_set(b.ravel()); im.update(); im.filepath_raw=f'{OUT}/{name}.webp'; im.file_format='WEBP'; im.save(filepath=f'{OUT}/{name}.webp',quality=q); print(name,w,h,os.path.getsize(f'{OUT}/{name}.webp')//1024,'KB')
def load(f):
    im=bpy.data.images.load(f); im.colorspace_settings.name='Non-Color'; w,h=im.size; a=np.empty(w*h*4,'f4'); im.alpha_mode='CHANNEL_PACKED'; im.pixels.foreach_get(a); return (a.reshape(h,w,4)*255+.5).astype('u1')
for s in'we':
    for f in range(4): save(load(f'{PN}/{s}{f}.png'),f'pano_{s}{f}',86,True); save(load(f'{PN}/n{s}{f}.png')[...,:3],f'night_{s}{f}',75)
