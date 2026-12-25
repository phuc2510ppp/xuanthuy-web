import bpy,math,sys
from mathutils import Vector
W,H=1200,750
def moi():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    import addon_utils
    try: addon_utils.enable('cycles')
    except Exception: pass
    s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=SPP; s.cycles.use_denoising=True
    s.cycles.max_bounces=5
    s.render.resolution_x=W;s.render.resolution_y=H;s.render.resolution_percentage=PC
    s.view_settings.view_transform='AgX'
    try: s.view_settings.look='AgX - Medium High Contrast'
    except Exception: pass
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.62,.78,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.85
    l=bpy.data.lights.new('s','SUN');l.energy=3.6;l.angle=.06;l.color=(1,.95,.86);o=bpy.data.objects.new('s',l);o.rotation_euler=(math.radians(48),math.radians(8),math.radians(-38));s.collection.objects.link(o)
MAT={}
def mat(n,c,r=.55,m=0,coat=0):
    k=bpy.data.materials.get(n)
    if k: return k
    k=bpy.data.materials.new(n);k.use_nodes=True;b=k.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if 'Coat Weight' in b.inputs:b.inputs['Coat Weight'].default_value=coat
    return k
def M(n):
    return {'nhua':lambda:mat(n,(.075,.083,.1),.9),'trang':lambda:mat(n,(.92,.92,.9),.6),'co':lambda:mat(n,(.13,.33,.10),.95),'via':lambda:mat(n,(.55,.56,.58),.8),'xanh':lambda:mat(n,(.02,.14,.62),.25,0,.6),'do':lambda:mat(n,(.7,.03,.03),.25,0,.6),'den':lambda:mat(n,(.015,.015,.018),.55),'xam':lambda:mat(n,(.25,.27,.3),.35,.7),'kinh':lambda:mat(n,(.03,.06,.09),.05,.2,1),'bac':lambda:mat(n,(.6,.62,.65),.2,.9),'vang':lambda:mat(n,(.95,.6,.03),.5),'da':lambda:mat(n,(.75,.48,.33),.6),'ao':lambda:mat(n,(.9,.92,.95),.8),'quan':lambda:mat(n,(.05,.08,.16),.85),'cam':lambda:mat(n,(.95,.25,.03),.45),'la':lambda:mat(n,(.08,.25,.07),.9),'go':lambda:mat(n,(.25,.13,.06),.8),'xetrang':lambda:mat(n,(.85,.86,.88),.2,0,.8),'den_do':lambda:mat(n,(.8,.02,.02),.2)}[n]()
def dat(o,m,cha=None,smooth=False):
    o.data.materials.append(M(m))
    if smooth:
        for p in o.data.polygons:p.use_smooth=True
    if cha:o.parent=cha
    return o
def hop(x,y,z,a,b,c,m,cha=None,bo=0,rot=(0,0,0),seg=4):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=rot);o=bpy.context.object;o.scale=(a,b,c);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bo:
        d=o.modifiers.new('b','BEVEL');d.width=bo;d.segments=seg
    return dat(o,m,cha,bool(bo))
def cau(x,y,z,r,m,cha=None,s=(1,1,1),rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=36,ring_count=20,rotation=rot);o=bpy.context.object;o.scale=s;return dat(o,m,cha,True)
def ong(p,q,r,m,cha=None,r2=None):
    p,q=Vector(p),Vector(q);d=q-p
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d.length,location=(p+q)/2,vertices=24)
    else: bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r2,depth=d.length,location=(p+q)/2,vertices=24)
    o=bpy.context.object;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();dat(o,m,cha,True);
    cau(*p,r,m,cha);cau(*q,r if r2 is None else r2,m,cha);return o
def xuyen(x,y,z,R,r,m,cha=None,rot=(math.pi/2,0,0)):
    bpy.ops.mesh.primitive_torus_add(location=(x,y,z),rotation=rot,major_radius=R,minor_radius=r,major_segments=48,minor_segments=14);return dat(bpy.context.object,m,cha,True)
def khoi(pts,day,m,cha=None,bo=.03):   # biên dạng (x,z) đùn theo y
    me=bpy.data.meshes.new('k');n=len(pts);v=[(x,-day/2,z) for x,z in pts]+[(x,day/2,z) for x,z in pts]
    f=[list(range(n))[::-1],list(range(n,2*n))]+[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)]
    me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new('k',me);bpy.context.collection.objects.link(o)
    import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free()
    if bo:
        d=o.modifiers.new('b','BEVEL');d.width=bo;d.segments=4;d.limit_method='ANGLE'
    dat(o,m,cha)
    if bo:
        w=o.modifiers.new('w','WEIGHTED_NORMAL')
        for p in me.polygons:p.use_smooth=True
    return o
def day(ten='g'):
    o=bpy.data.objects.new(ten,None);bpy.context.collection.objects.link(o);return o
def nguoi(g,ngoi=True,ao='ao'):
    # người ngồi xe máy, mặt nhìn +x
    ong((-.10,0,.86),(-.02,0,1.28),.155,ao,g,.17)               # thân
    cau(-.02,0,1.36,.075,'da',g); cau(.0,0,1.56,.155,'cam',g,(1.08,.98,1)); cau(.07,0,1.52,.128,'kinh',g,(1,.92,.72))
    hop(-.0,0,1.455,.30,.292,.035,'den',g,.012)
    for s in(-1,1):
        ong((-.03,s*.19,1.27),(.16,s*.27,1.06),.052,ao,g); ong((.16,s*.27,1.06),(.43,s*.27,1.02),.042,'da',g); cau(.45,s*.27,1.02,.05,'da',g)
        ong((-.08,s*.10,.84),(.27,s*.16,.76),.082,'quan',g,.068); ong((.27,s*.16,.76),(.12,s*.17,.36),.064,'quan',g,.05); hop(.18,s*.17,.315,.27,.10,.09,'den',g,.035)
def xemay(x,y,huong,nghieng=0,ng=True,ao='ao',z=0):
    g=day('xe')
    for wx in(-.62,.62):
        xuyen(wx,0,.30,.255,.045,'den',g); xuyen(wx,0,.30,.215,.016,'bac',g); ong((wx,-.05,.30),(wx,.05,.30),.05,'xam',g)
        for i in range(8):
            a=i*math.pi/4; ong((wx,0,.30),(wx+.21*math.cos(a),0,.30+.21*math.sin(a)),.006,'bac',g)
    for s in(-1,1): ong((.62,s*.075,.30),(.40,s*.075,.92),.018,'bac',g); ong((-.62,s*.10,.30),(-.45,s*.10,.70),.022,'xam',g)
    khoi([(.47,.56),(.55,.60),(.76,.61),(.86,.50),(.80,.585),(.64,.665),(.50,.64)],.11,'xanh',g,.012)
    khoi([(.44,.98),(.52,.80),(.44,.50),(.26,.34),(.20,.40),(.30,.62),(.32,.95)],.30,'xanh',g,.035)        # yếm
    khoi([(.36,.52),(.12,.42),(-.05,.55),(-.25,.62),(-.62,.68),(-.80,.79),(-.82,.72),(-.55,.50),(-.20,.36),(.20,.30)],.17,'xanh',g,.03)
    khoi([(.02,.66),(-.10,.76),(-.45,.80),(-.80,.86),(-.84,.80),(-.5,.70),(-.1,.62)],.24,'den',g,.035)   # yên
    hop(-.06,0,.33,.34,.22,.22,'xam',g,.05); ong((-.02,.13,.24),(-.72,.15,.30),.04,'bac',g); hop(-.86,0,.76,.05,.13,.07,'den_do',g,.015)
    khoi([(.37,.96),(.52,.94),(.50,1.10),(.40,1.12)],.24,'xanh',g,.04); cau(.515,0,1.01,.07,'xetrang',g,(.45,1,.9))
    ong((.42,-.33,1.04),(.42,.33,1.04),.016,'den',g)
    for s in(-1,1): ong((.42,s*.24,1.04),(.42,s*.34,1.04),.024,'den',g); ong((.44,s*.22,1.05),(.40,s*.27,1.23),.008,'den',g); cau(.40,s*.28,1.26,.05,'den',g,(.3,1.1,.75))
    if ng: nguoi(g,ao=ao)
    g.location=(x,y,z);g.rotation_euler=(nghieng,0,huong);return g
def oto(x,y,huong,m='xetrang',z=0,doc=0,bien=True):
    g=day('oto')
    khoi([(-2.0,.36),(-2.07,.62),(-2.02,.98),(-1.72,1.03),(.92,1.01),(1.72,.90),(2.03,.74),(2.07,.50),(2.0,.32),(1.0,.24),(-1.0,.24)],1.70,m,g,.10)
    khoi([(-1.86,1.0),(-1.42,1.46),(-.95,1.52),(.10,1.50),(.42,1.38),(1.06,.98)],1.44,'kinh',g,.09)
    khoi([(-1.42,1.455),(-.95,1.53),(.10,1.515),(.44,1.385),(.20,1.40),(-.95,1.44)],1.40,m,g,.03)
    for s in(-1,1):
        for px,a in((-.42,.09),(-1.36,.12)): hop(px,s*.722,1.24,a,.03,.46,m,g,.01)
        ong((1.0,s*.70,1.02),(.40,s*.68,1.40),.032,m,g)
        for wx in(-1.27,1.29):
            xuyen(wx,s*.76,.32,.235,.095,'den',g); bpy.ops.mesh.primitive_cylinder_add(radius=.20,depth=.17,location=(wx,s*.78,.32),rotation=(math.pi/2,0,0),vertices=40);dat(bpy.context.object,'bac',g,False)
            for i in range(5):
                a=i*2*math.pi/5; ong((wx,s*.872,.32),(wx+.16*math.cos(a),s*.872,.32+.16*math.sin(a)),.014,'den',g)
            xuyen(wx,s*.845,.36,.355,.028,'den',g)
        cau(1.93,s*.62,.74,.14,'bac',g,(.5,1.2,.6)); cau(-2.0,s*.66,.86,.12,'den_do',g,(.4,1.1,.8)); hop(.72,s*.92,1.05,.16,.18,.13,m,g,.05)
        hop(-.15,s*.862,.92,.17,.02,.03,'bac',g,.008); hop(-1.0,s*.862,.92,.17,.02,.03,'bac',g,.008)
    hop(2.06,0,.52,.04,1.0,.16,'den',g,.02)
    if bien:
        hop(-.45,0,1.60,.16,.86,.20,'xanh',g,.03); chu('TẬP LÁI',-.36,0,1.60,.17,'trang',(math.pi/2,0,math.pi/2),g)
    g.location=(x,y,z);g.rotation_euler=(0,doc,huong);return g
FONT=None
def chu(t,x,y,z,c,m='trang',rot=(0,0,0),cha=None,day_=.004):
    global FONT
    cu=bpy.data.curves.new('t','FONT');cu.body=t;cu.size=c;cu.align_x='CENTER';cu.align_y='CENTER';cu.extrude=day_
    import glob
    p='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';cu.font=bpy.data.fonts.load(p,check_existing=True)
    o=bpy.data.objects.new('t',cu);bpy.context.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=rot;cu.materials.append(M(m))
    if cha:o.parent=cha
    return o
def vach(x,y,a,b,m='trang',goc=0,z=.006):
    o=hop(x,y,z,a,b,.006,m,None,0,(0,0,goc));return o
def duong_vien(pts,r=.05,dong=False,m='trang',z=.006):
    # dải sơn phẳng theo đường gấp khúc
    n=len(pts);v=[];f=[]
    for i,p in enumerate(pts):
        a=Vector(pts[(i-1)%n] if dong or i>0 else pts[i]);b=Vector(pts[(i+1)%n] if dong or i<n-1 else pts[i]);d=(b-a).normalized();k=Vector((-d.y,d.x))*r
        v+= [(p[0]+k.x,p[1]+k.y,z),(p[0]-k.x,p[1]-k.y,z)]
    for i in range(n if dong else n-1):
        j=(i+1)%n;f.append([2*i,2*j,2*j+1,2*i+1])
    me=bpy.data.meshes.new('v');me.from_pydata(v,[],f);me.update()
    import bmesh;b=bmesh.new();b.from_mesh(me)
    for q in b.faces:
        if q.normal.z<0:q.normal_flip()
    b.to_mesh(me);b.free();o=bpy.data.objects.new('v',me);bpy.context.collection.objects.link(o);dat(o,m);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.004;return o
def san(a,b,cx=0,cy=0):
    hop(cx,cy,-.05,a,b,.1,'nhua'); hop(cx,cy,-.13,a+1.0,b+1.0,.2,'via'); hop(cx,cy,-.3,400,400,.3,'co')
def cay(x,y,k=1):
    ong((x,y,0),(x,y,1.5*k),.10*k,'go')
    for dx,dy,dz,r in((0,0,2.3,1.0),(.6,.2,1.9,.7),(-.55,.3,1.95,.72),(.1,-.55,1.9,.7),(0,.1,3.0,.65)): cau(x+dx*k,y+dy*k,dz*k,r*k,'la')
def coc(x,y):
    hop(x,y,.02,.34,.34,.04,'cam',None,.01); ong((x,y,.03),(x,y,.62),.12,'cam',None,.03); ong((x,y,.28),(x,y,.40),.083,'trang',None,.066)
def may(vt,nhin,tieu=35,f=None):
    c=bpy.data.cameras.new('c');c.lens=tieu;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=vt;o.rotation_euler=(Vector(nhin)-Vector(vt)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.camera=o
    if f:c.dof.use_dof=True;c.dof.focus_distance=(Vector(nhin)-Vector(vt)).length;c.dof.aperture_fstop=f
def cung(cx,cy,r,a,b,n=60): return [(cx+r*math.cos(a+(b-a)*i/n),cy+r*math.sin(a+(b-a)*i/n)) for i in range(n+1)]
# ---- 4 hình xe máy, kích thước QCVN 15:2026/BCA hạng A1 ----
def so8(cx,cy):
    R1,R0,c=3.0,2.3,5.7/2
    for s in(-1,1): duong_vien(cung(cx+s*c,cy,R0,0,2*math.pi,96)[:-1],.05,True)
    # viền ngoài: hai cung lớn nối nhau ở eo giữa bằng hai cung lõm bán kính R0
    k=math.sqrt((R1+R0)**2-c**2); a=math.atan2(k,c)      # tâm cung lõm (0,±k)
    p=cung(cx+c,cy,R1,-(math.pi-a),math.pi-a,90)
    p+=cung(cx,cy+k,R0,-a,-(math.pi-a),30)
    p+=cung(cx-c,cy,R1,a,2*math.pi-a,90)
    p+=cung(cx,cy-k,R0,math.pi-a,a,30)
    q=[p[0]]
    for t in p[1:]:
        if (Vector(t)-Vector(q[-1])).length>.02:q.append(t)
    duong_vien(q,.05,True)
def thang(x,y,dai=18): 
    for s in(-1,1): vach(x,y+s*.35,dai,.10)
def can(x,y,dai=18):
    for s in(-1,1): vach(x,y+s*1.55,dai,.10)
    for i in range(5): vach(x-dai/2+4.5*i,y+(1 if i%2 else -1)*.75,.10,1.5)
def goghe(x,y,dai=15):
    for s in(-1,1): vach(x,y+s*.55,dai,.08)
    for i in range(11): hop(x-dai/2+1.5*i,y,.025,.18,.9,.05,'trang',None,.02)
def nen(xs,ys):
    import random;random.seed(4)
    for i in range(14): cay(xs[0]+(xs[1]-xs[0])*i/13+random.uniform(-.8,.8),ys+random.uniform(-1.5,1.5),random.uniform(1.1,1.7))
def canh(n):
    moi()
    if n=='tong':
        san(27,17); so8(-6.5,4.2); thang(-1,-1.2); can(-1,-4.1,18); goghe(0,-7.0)
        chu('1',-12.6,7.3,.012,1.3,'vang');chu('2',9.3,-1.2,.012,1.3,'vang');chu('3',9.3,-4.1,.012,1.3,'vang');chu('4',9.3,-7.0,.012,1.3,'vang')
        a=math.radians(200);xemay(-6.5-2.85+2.65*math.cos(a),4.2+2.65*math.sin(a),a-math.pi/2,0.10); xemay(6,5.2,math.radians(200),0,False)
        nen((-16,16),12.5); may((8.4,-20.5,17.5),(.1,-1.9,0),34)
    if n=='so8':
        san(17,12); so8(0,0); a=math.radians(-62);xemay(2.85+2.65*math.cos(a),2.65*math.sin(a),a+math.pi/2,-.13)
        for x,y in((-7.4,-4.6),(7.6,4.6),(-7.4,4.6)):coc(x,y)
        nen((-13,13),9.5); may((6.6,-9.6,5.0),(.35,-.5,.35),35)
    if n=='thang':
        san(26,9); thang(0,0);xemay(-1.2,0,0); nen((-14,16),8); coc(9.6,1.2);coc(9.6,-1.2); may((3.6,-3.7,1.9),(-.7,0,.6),35)
    if n=='can':
        san(24,10); can(0,0);xemay(-1.6,-.55,math.radians(24),-.05); nen((-14,16),8.5); may((7.6,-5.4,4.3),(-.5,-.1,.2),35)
    if n=='goghe':
        san(24,9); goghe(0,0);xemay(-.75,0,0); nen((-14,16),8); may((3.7,-3.9,1.7),(-.5,0,.55),35)
    if n=='doc':
        hop(0,0,-.3,400,400,.3,'co');hop(-12,0,-.05,12,4.6,.1,'nhua');dai=15;h=1.5;g=math.atan2(h,dai)
        khoi([(-6,0.0),(9,h),(13,h),(28,h),(28,-.2),(-6,-.2)],4.6,'nhua',None,0)
        for s in(-1,1):
            khoi([(-6,.0),(9,h),(28,h),(28,h+.16),(9,h+.16),(-6,.16)],.18,'via',None,.02).location.y=s*2.4
            for i in range(10):
                x=-5+i*1.55;hop(x,s*1.95,(x+6)/dai*h+.004,.9,.08,.006,'trang',None,0,(0,-g,0))
        vx=2.1;hop(vx,0,(vx+6)/dai*h+.006,.35,3.9,.008,'trang',None,0,(0,-g,0))
        cx=vx-2.35;oto(cx,-.1,0,'xetrang',(cx+6)/dai*h,-g)
        ong((vx+.1,2.75,(vx+6)/dai*h),(vx+.1,2.75,3.3),.045,'bac');
        o=hop(vx+.08,2.75,3.15,.05,.9,.62,'xanh',None,.02);chu('DỪNG',vx+.04,2.75,3.15,.23,'trang',(math.pi/2,0,-math.pi/2))
        nen((-14,26),9); may((-6.4,-9.2,3.6),(1.0,.2,1.05),35)
    if n in('doc_ghep','ngang'):
        a_,b_=4.1,1.72
        if n=='doc_ghep':     # lùi vào chuồng dọc
            Ld,Rd=a_+1.0,b_+.6; san(20,15)
            vach(0,-1.0,14,.12); 
            for x0,x1 in((-7,-Rd/2),(Rd/2,7)): vach((x0+x1)/2,2.4+0,x1-x0,.12)
            for s in(-1,1): vach(s*Rd/2,2.4+Ld/2,.12,Ld)
            vach(0,2.4+Ld,Rd+.12,.12)
            oto(.22,2.75,math.radians(-76)); 
            for s in(-1,1):coc(s*(Rd/2+.55),2.4+Ld+.1);coc(s*6.6,2.95)
            nen((-13,13),12.5); may((-6.8,-6.6,6.4),(.2,2.9,.3),32)
        else:
            Lg,Rg=1.5*a_,1.25*b_; san(20,11)
            vach(0,-3.0,16,.12)
            for x0,x1 in((-8,-Lg/2),(Lg/2,8)): vach((x0+x1)/2,.9,x1-x0,.12)
            for s in(-1,1): vach(s*Lg/2,.9+Rg/2,.12,Rg)
            vach(0,.9+Rg,Lg+.12,.12)
            oto(.75,.95,math.radians(-27))
            for s in(-1,1):coc(s*(Lg/2+.5),.9+Rg)
            nen((-13,13),8.5); may((-5.6,-8.0,5.6),(.3,.8,.2),33)
    if n=='mangtheo':
        hop(0,0,-.05,14,9,.1,'go');hop(0,0,-.02,14,9,.06,'xanh')
        # mũ bảo hiểm
        g=day();cau(0,0,.95,1.0,'cam',g,(1.12,1,1));cau(.36,0,.80,.84,'kinh',g,(1,.95,.66));xuyen(.02,0,.42,.90,.085,'den',g,(0,0,0));cau(-.25,0,1.15,.80,'do',g,(1,.30,1.02));g.location=(-1.75,.75,-.30);g.rotation_euler=(0,0,math.radians(-55))
        # thẻ minh họa, không có thông tin
        t=hop(1.6,-.95,.10,1.72,1.08,.05,'xetrang',None,.05,(0,0,math.radians(12)));g=day();hop(-.52,.08,.135,.30,.24,.02,'vang',g,.03);hop(-.52,.08,.147,.30,.015,.004,'den',g);hop(-.52,.08,.147,.015,.24,.004,'den',g)
        for i,w in enumerate((.75,.62,.7)): hop(.18+(w-.75)/2,.24-.2*i,.128,w,.07,.006,'xam',g)
        g.location=(1.6,-.95,0);g.rotation_euler=(0,0,math.radians(12))
        # giày
        for i,(x,y,r) in enumerate(((1.35,1.55,-20),(2.15,1.2,-14))):
            g=day();khoi([(-.62,.02),(.66,.02),(.72,.14),(.55,.27),(.12,.42),(-.12,.62),(-.6,.62),(-.66,.2)],.44,'ao',g,.10);hop(.02,0,.045,1.36,.47,.11,'den',g,.045)
            for k in range(4): hop(.10+k*.1,0,.47-k*.045,.03,.30,.03,'xam',g,.01,(0,.42,0))
            g.location=(x,y,.0);g.rotation_euler=(0,0,math.radians(r))
        # bút, chai nước
        ong((-.75,-1.45,.09),(.35,-1.75,.09),.055,'do');ong((.35,-1.75,.09),(.5,-1.79,.09),.05,'bac',None,.012)
        ong((3.35,.35,.02),(3.35,.35,1.15),.30,'kinh');ong((3.35,.35,1.22),(3.35,.35,1.42),.13,'xetrang');hop(3.35,.35,.6,.0,.0,.0,'xanh') if 0 else None
        l=bpy.data.lights.new('a','AREA');l.energy=150;l.size=5;o=bpy.data.objects.new('a',l);o.location=(-3,-3,6);o.rotation_euler=(math.radians(28),math.radians(-24),0);bpy.context.collection.objects.link(o)
        may((.75,-6.4,5.2),(.65,.05,.25),40)
    s=bpy.context.scene;s.render.image_settings.file_format='PNG';s.render.filepath=f'/home/claude/anh3d/ra/{n}.png';bpy.ops.render.render(write_still=True)
SPP=int(sys.argv[1]);PC=int(sys.argv[2])
for n in sys.argv[3:]: canh(n)
